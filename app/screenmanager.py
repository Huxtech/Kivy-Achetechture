from importlib import import_module

from kivy import platform
from kivymd.app import MDApp
from kivy.core.window import Window
from kivy.properties import DictProperty
from kivymd.uix.screenmanager import MDScreenManager


class AppScreenManager(MDScreenManager):
    screens_config = DictProperty(
        {
            "index screen": {
                "main": ("app.index.main", "IndexScreen")
            },
            "home screen": {
                "main": ("app.home.main", "HomeScreen")
            }
        }
    )

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        Window.bind(on_keyboard=self._go_back)

    def on_current(self, instance, value):
        if not self.has_screen(value):
            screen_data = self.screens_config[value]
            presentation_module_path, presentation_class_name = screen_data["main"]
            presentation_module = import_module(presentation_module_path)
            presentation_class = getattr(presentation_module, presentation_class_name)
            presentation = presentation_class()
            presentation.app = MDApp.get_running_app()
            self.add_widget(presentation)
        supra = super().on_current(instance, value)
        return supra

    def _go_back(self, _window, key, *_args):
        if key in [27, 1073742106]:
            if self.screens.index(self.current_screen) == 0 and platform == "android":
                from android import mActivity
                mActivity.moveTaskToBack(True)  #Reset to exit app instead of sending app to backgrond with toast notification.
                return True
            self.current = self.previous()
            return True

