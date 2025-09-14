import os
os.environ["KIVY_GL_BACKEND"] = "angle_sdl2"

from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.image import Image
from kivy.uix.gridlayout import GridLayout



class MyApp(App):
    def build(self):
        layout = GridLayout()
        layout.cols = 1
        layout.size_hint = (0.6, 0.7)

        layout.pos_hint = {
                                "center_x": 0.5,
                                "center_y": 0.5
                                }
        layout.add_widget(Image(source='JesGid.jpg'))


        self.greeting = Label(
                                text = "What's your name",
                                font_size = 18,
                                color = 'orange'
                            )

        layout.add_widget(self.greeting)

        self.user = TextInput(
                                multiline = False,
                                padding_y = (20, 20),
                                size_hint = (1, 0.5),
                                password = False,
                            )

        layout.add_widget(self.user)

        self.button = Button(
                                text = "GREET",
                                size_hint = (1, 0.5),
                                bold = True,
                                background_color = 'orange',
                            )

        self.button.bind(on_press = self.callback)
        layout.add_widget(self.button)
        self.title = "First_KIVY_project"

        return layout


    def callback(self, instance):
        self.greeting.text = "Hello " + self.user.text + "!"


app = MyApp()
app.run()
