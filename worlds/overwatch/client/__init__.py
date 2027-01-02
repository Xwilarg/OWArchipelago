import asyncio
import Utils
from typing import Optional
from CommonClient import logger, server_loop, gui_enabled
from .context import OverwatchContext
from .. import heroes, maps

import glob
import os
import ctypes.wintypes

def main(connect: Optional[str] = None, password: Optional[str] = None, name: Optional[str] = None):
    Utils.init_logging("Overwatch Client")

    def get_documents_folder() -> str: #https://stackoverflow.com/a/30924555
        CSIDL_PERSONAL = 5       # My Documents
        SHGFP_TYPE_CURRENT = 0   # Get current, not default value

        buf= ctypes.create_unicode_buffer(ctypes.wintypes.MAX_PATH)
        ctypes.windll.shell32.SHGetFolderPathW(None, CSIDL_PERSONAL, None, SHGFP_TYPE_CURRENT, buf)

        return buf.value

    def get_file_new_content(file: str, position: int) -> list[str]:
        lines = []

        with open(file, encoding="utf-8") as f:
            for _ in range(position):
                next(f)
            for line in f:
                if not line.endswith('\n'): # We are reading in the middle of a line that is being written, not sure if that can really happen
                    break

                lines.append(line)
        return lines

    async def parse_game_data(ctx: OverwatchContext, line: str) -> None:
        data = line[11:].replace("\n", "").split(",")
        match data[0]:
            case "MATCH_END_HERO":
                if int(data[2]) <= int(data[3]): # Loss or draw
                    return

                hero_id = next((i for i, hero in heroes.items() if hero.name == data[1]), None)

                if hero_id == None:
                    logger.warning(f"Player hero was {data[1]} but no loaded data match this")
                    return

                if hero_id not in [x.item for x in ctx.items_received]:
                    logger.warning(f"Player hero was {data[1]} but this item wasn't unlocked yet")
                    return


                await ctx.check_locations([ hero_id ])
                return

            case "MATCH_END_MAP":
                if int(data[2]) <= int(data[3]): # Loss or draw
                    return

                level_id = next((i for i, level in maps.items() if level.name == data[1]), None)

                if level_id == None:
                    logger.warning(f"Played map was {data[1]} but no loaded data match this")
                    return

                if level_id not in [x.item for x in ctx.items_received]:
                    logger.warning(f"played map was {data[1]} but this item wasn't unlocked yet")
                    return

                await ctx.check_locations([ level_id ])
                return

            case "ROUND_START":
                logger.info("Start of round detected")

            case "TICK":
                return # TODO: This will be used later to check if player is still in an ongoing match

            case "ROUND_END" | "TICK" | "ELIMINATION" | "OBJECTIVE_1" | "OBJECTIVE_2" | "OBJECTIVE_3":
                return # TODO: Will be used later to send more locations

            case _:
                logger.warning(f"Unknown log key {data[0]}")
                return

    def get_latest_logfile(log_path: str) -> str | None:
        list_of_files = glob.glob(f"{log_path}/Log-*.txt")
        return max(list_of_files, key=os.path.getctime, default=None)

    async def check_logs_loop(ctx: OverwatchContext):
        try:
            await check_logs_loop_inner(ctx)
        except Exception as e:
            logger.error(f"Failed to run logs loop: {e}")

    async def check_logs_loop_inner(ctx: OverwatchContext):
        log_path = f"{get_documents_folder()}/Overwatch/Workshop"
        file = get_latest_logfile(log_path)
        read_index = 0

        if file != None:
            logger.info(f"Existing log file found {file}, if you are not already in a match this will get updaated once you join one")
            read_index = len(get_file_new_content(file, 0))
        else:
            logger.info(f"No existing log file found, this will get updated once you join a match")


        while not ctx.exit_event.is_set():
            try:
                if ctx.slot != None: # We are connected to a slot
                    latest_file = get_latest_logfile(log_path)
                    if latest_file != None:
                        if latest_file != file: # New file, probably the start of a new match
                            file = latest_file
                            logger.info(f"New log file found {latest_file}")
                            new_content = get_file_new_content(file, 0)
                            for line in new_content:
                                await parse_game_data(ctx, line)
                            read_index = len(new_content)
                        else: # Reading logs of an ongoing match
                            new_content = get_file_new_content(file, read_index)
                            for line in new_content:
                                await parse_game_data(ctx, line)
                                read_index += 1
            except Exception as e:
                logger.error(f"An exception was throw inside logs loop: {e}")
            await asyncio.sleep(2)

    async def _main(connect: Optional[str], password: Optional[str], name: Optional[str]):
        ctx = OverwatchContext(connect, password)

        ctx.auth = name
        ctx.server_task = asyncio.create_task(server_loop(ctx), name="ServerLoop")
        log_task = asyncio.create_task(check_logs_loop(ctx), name="LogCheckerLoop")

        if gui_enabled:
            ctx.run_gui()

        await ctx.exit_event.wait()
        await ctx.shutdown()

    asyncio.run(_main(connect, password, name))