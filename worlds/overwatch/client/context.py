
from CommonClient import CommonContext

class OverwatchContext(CommonContext):
    game = "Overwatch"
    items_handling = 0b111

    async def server_auth(self, password_requested: bool = False):
        if password_requested and not self.password:
            await super(OverwatchContext, self).server_auth(password_requested)
        await self.get_username()
        await self.send_connect()