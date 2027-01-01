from kvui import GameManager
from kivy.uix.layout import Layout
from .workshop import get_file

from kivy.core.clipboard import Clipboard
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDButton, MDButtonText
from kivy.uix.textinput import TextInput

class OverwatchManager(GameManager):
    base_title = "Overwatch Client"

    def build(self) -> Layout:
        layout = super().build()
        self.workshop_panel = WorkshopTrackerPanel(self.ctx)
        self.add_client_tab("Configuration", self.workshop_panel)
        return layout

class WorkshopTrackerPanel(MDBoxLayout):
    config_text: TextInput
    copy_button_text: MDButton
    config: str = ""

    def __init__(self, ctx, **kwargs):
        super().__init__(orientation="vertical", **kwargs)
        self.ctx = ctx
        self._render()
        self.refresh()

    def _render(self) -> None:
        self.config_text = TextInput(
            text="Loading configuration...",
            readonly=True,
            background_color=(0.0, 0.0, 0.0, 0.0),
            foreground_color=(1.0, 1.0, 1.0, 1.0)
        )
        self.copy_button_text = MDButtonText(text="Copy")

        self.add_widget(self.config_text)
        self.add_widget(MDButton(
            self.copy_button_text,
            on_release=self.on_copy_config
        ))

    def refresh(self) -> None:
        self.config = get_file(self.ctx)
        self.config_text.text = self.config
        self.copy_button_text.text = "Copy"

    def on_copy_config(self, _button) -> None:
        Clipboard.copy(self.config)
        self.copy_button_text.text = "Copied"