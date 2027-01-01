from kvui import GameManager
from kivy.uix.layout import Layout
from kivymd.uix.scrollview import MDScrollView

class OverwatchManager(GameManager):
    base_title = "Overwatch Client"

    def build(self) -> Layout:
        layout = super().build()
        self.add_client_tab("Configuration  ", WorkshopTrackerPanel(self.ctx))
        return layout

class WorkshopTrackerPanel(MDScrollView):
    def __init__(self, ctx, **kwargs):
        super().__init__(**kwargs)

    def _render(self) -> None:
        pass