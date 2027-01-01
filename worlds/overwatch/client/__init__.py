import asyncio
import Utils
from typing import Optional
from CommonClient import server_loop, gui_enabled
from .context import OverwatchContext

def main(connect: Optional[str] = None, password: Optional[str] = None, name: Optional[str] = None):
    Utils.init_logging("Overwatch Client")

    async def check_logs_loop(ctx):
        while not ctx.exit_event.is_set():
            if ctx.slot != None:
                pass # TODO
            await asyncio.sleep(1)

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