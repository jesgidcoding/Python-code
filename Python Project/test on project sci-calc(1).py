import os
os.environ["KIVY_GL_BACKEND"] = "angle_sdl2"

# from kivy.config import Config
# Config.set('graphics', 'fullscreen', 'auto')  # or '1' for true fullscreen, 'auto' for smart fullscreen

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.popup import Popup


class MyApp(App):
    def build(self):
        main_layout = BoxLayout(orientation='vertical')

        form_layout = GridLayout(cols=2)

        self.label = Label(text="Name:", color=[1, 1, 1, 1])
        form_layout.add_widget(self.label)

        self.input = TextInput(padding=[10, 10, 10, 10],
                               multiline = False,
                               hint_text="Enter your name, ")
        form_layout.add_widget(self.input)

        form_layout.add_widget(Label(text="Email:", color=[1, 1, 1, 1]))
        self.email_input = TextInput(padding=[10, 10, 10, 10],
                                     multiline = False,
                                     hint_text="Enter your email, ")

        form_layout.add_widget(self.email_input)

        form_layout.add_widget(Label(text="Age:", color=[1, 1, 1, 1]))
        self.age_input = TextInput(padding=[10, 10, 10, 10],
                                   multiline = False,
                                   hint_text="Enter your age, ")
        form_layout.add_widget(self.age_input)

        form_layout.add_widget(Label(text="Gender:", color=[1, 1, 1, 1]))
        self.gender_input = TextInput(padding=[10, 10, 10, 10],
                                     multiline = False,
                                      hint_text="Enter your gender, ")
        form_layout.add_widget(self.gender_input)

        form_layout.add_widget(Label(text="Height:", color=[1, 1, 1, 1]))
        self.height_input = TextInput(padding=[10, 10, 10, 10],
                                     multiline = False,
                                      hint_text="Enter your height, ")
        form_layout.add_widget(self.height_input)

        form_layout.add_widget(Label(text="color:", color=[1, 1, 1, 1]))
        self.color_input = TextInput(padding=[10, 10, 10, 10],
                                     multiline = False,
                                     hint_text="Enter your color, ")
        form_layout.add_widget(self.color_input)


        main_layout.add_widget(form_layout)

        button = Button(text="Submit")
        button.bind(on_press=self.on_button_press)
        main_layout.add_widget(button)

        self.title = "test on project sci_calc(2)"
        return main_layout

    def on_button_press(self, instance):
        name = self.input.text.strip()
        email = self.email_input.text.strip()
        age = self.age_input.text.strip()
        gender = self.gender_input.text.strip()
        height = self.height_input.text.strip()
        color = self.color_input.text.strip()

        # Simple validation
        if not name or not email:
            self.show_popup("ERROR!!", "Please fill in all fields.")
        elif "@gmail" not in email or ".com" not in email:
            self.show_popup("Invalid Email", "Please enter a valid email address.")
        else:
            message = f"Hey {name},\nYour email is: {email}. You are {age} years old, a {gender}, and {height} in height, with a skin color {color}"
            self.show_popup("Submission Info", message)

    def show_popup(self, title, message):
        content = BoxLayout(orientation='vertical', padding=10, spacing=10)
        content.add_widget(Label(text=message))

        close_button = Button(text="Close", size_hint_y=None, height=40)
        popup = Popup(title=title, content=content, size_hint=(None, None), size=(700, 200), auto_dismiss=False)
        close_button.bind(on_release=popup.dismiss)

        content.add_widget(close_button)
        popup.open()


if __name__ == '__main__':
    MyApp().run()