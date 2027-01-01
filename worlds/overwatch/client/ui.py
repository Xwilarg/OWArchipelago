from kvui import GameManager
from kivy.uix.layout import Layout

from kivymd.uix.boxlayout import MDBoxLayout
from kivy.uix.textinput import TextInput

class OverwatchManager(GameManager):
    base_title = "Overwatch Client"

    def build(self) -> Layout:
        layout = super().build()
        self.add_client_tab("Configuration", WorkshopTrackerPanel(self.ctx))
        return layout

class WorkshopTrackerPanel(MDBoxLayout):
    def __init__(self, ctx, **kwargs):
        super().__init__(orientation="vertical", **kwargs)
        self.ctx = ctx
        self._render()

    def _render(self) -> None:
        self.add_widget(TextInput(
            text="Configuration",
            readonly=True,
        ))