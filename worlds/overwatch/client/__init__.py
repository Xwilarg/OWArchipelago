import asyncio
import Utils
from typing import Optional
from CommonClient import logger, server_loop, gui_enabled
from .context import OverwatchContext

import glob
import os
import ctypes.wintypes

def main(connect: Optional[str] = None, password: Optional[str] = None, name: Optional[str] = None):
    Utils.init_logging("Overwatch Client")

    def get_documents_folder(): #https://stackoverflow.com/a/30924555
        CSIDL_PERSONAL = 5       # My Documents
        SHGFP_TYPE_CURRENT = 0   # Get current, not default value

        buf= ctypes.create_unicode_buffer(ctypes.wintypes.MAX_PATH)
        ctypes.windll.shell32.SHGetFolderPathW(None, CSIDL_PERSONAL, None, SHGFP_TYPE_CURRENT, buf)

        return buf.value

    def get_file_new_content(file: str, position: int) -> list[str]:
        lines = []

        with open(file) as f:
            for _ in range(position):
                next(f)
        for line in f:
            lines.append(line)
        return lines

    def parse_game_data(line: str) -> None:
        pass #TODO

    async def check_logs_loop(ctx):
        log_path = get_documents_folder() / "Overwatch" / "Workshop"
        file: str | None = None
        read_index = 0

        while not ctx.exit_event.is_set():
            if ctx.slot != None: # We are connected to a slot
                list_of_files = glob.glob(f"{log_path}/Log-*.txt")
                latest_file = max(list_of_files, key=os.path.getctime, default=None)

                if latest_file != None and latest_file != file:
                    file = latest_file
                    logger.info(f"Following {latest_file}")
                    read_index = len(get_file_new_content(file, read_index))
                elif latest_file != None:
                    new_content = get_file_new_content(file, read_index)
                    for line in new_content:
                        parse_game_data(line)
                        read_index += 1

                if file is None:
                    logger.info(f"Waiting for a game session to start...")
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