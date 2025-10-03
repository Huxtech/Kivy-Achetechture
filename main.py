from kivymd.app import MDApp
from kivy.properties import StringProperty
from app.screenmanager import AppScreenManager


class MainApp(MDApp):
    kv_file = StringProperty("imports.kv")
    
    def build(self):
        sm = AppScreenManager()
        sm.current = "index screen"
        return sm


if __name__ == "__main__":
    MainApp().run()
