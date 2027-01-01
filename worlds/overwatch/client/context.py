
from CommonClient import CommonContext

class OverwatchContext(CommonContext):
    game = "Overwatch"
    items_handling = 0b111 # All items

    async def server_auth(self, password_requested: bool = False):
        if password_requested and not self.password:
            await super(OverwatchContext, self).server_auth(password_requested)
        await self.get_username()
        await self.send_connect()

    def make_gui(self):
        from .ui import OverwatchManager
        return OverwatchManager

    def on_package(self, cmd: str, args: dict):
        if cmd == "ReceivedItems":
            self.ui.workshop_panel.refresh()