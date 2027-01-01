import asyncio
import Utils
from typing import Optional
from CommonClient import logger, server_loop, gui_enabled
from .context import OverwatchContext

def main(connect: Optional[str] = None, password: Optional[str] = None, name: Optional[str] = None):
    Utils.init_logging("Overwatch Client")

    async def _main(connect: Optional[str], password: Optional[str], name: Optional[str]):
        ctx = OverwatchContext(connect, password)

        ctx.auth = name
        ctx.server_task = asyncio.create_task(
            server_loop(ctx), name="ServerLoop")
        if gui_enabled:
            ctx.run_gui()

        await ctx.exit_event.wait()
        await ctx.shutdown()

    asyncio.run(_main(connect, password, name))