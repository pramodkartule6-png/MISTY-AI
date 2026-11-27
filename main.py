from kivy.app import App
from kivy.uix.label import Label

class MistyApp(App):
    def build(self):
        return Label(
            text="❤️ Hello Boss! Main MISTY AI hoon ❤️",
            font_size=24
        )

MistyApp().run()