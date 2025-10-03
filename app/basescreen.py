from kivy.properties import ObjectProperty
from kivymd.uix.screen import MDScreen


class BaseScreen(MDScreen):
    app = ObjectProperty(None)