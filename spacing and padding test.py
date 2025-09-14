import os
os.environ["KIVY_GL_BACKEND"] = "angle_sdl2"

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.graphics import Color, Rectangle


class ColoredWidget(Widget):
    def __init__(self, color=(1, 1, 1, 1), **kwargs):
        super().__init__(**kwargs)
        with self.canvas.before:
            Color(*color)
            self.rect = Rectangle(pos=self.pos, size=self.size)
        self.bind(pos=self.update_rect, size=self.update_rect)

    def update_rect(self, *args):
        self.rect.pos = self.pos
        self.rect.size = self.size


class MyLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'

        # Padding: [left, top, right, bottom]
        self.padding = 50

        # Spacing between children
        self.spacing = 20

        # Adding colored blocks
        self.add_widget(ColoredWidget(color=(1, 0, 0, 1)))   # Red
        self.add_widget(ColoredWidget(color=(0, 1, 0, 1)))   # Green
        self.add_widget(ColoredWidget(color=(0, 0, 1, 1)))   # Blue


class PaddingSpacingApp(App):
    def build(self):
        return MyLayout()


PaddingSpacingApp().run()