import os
os.environ["KIVY_GL_BACKEND"] = "angle_sdl2"

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.clock import Clock

class PasswordApp(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', padding=20, spacing=15, **kwargs)

        self.correct_password = "1403"
        self.trials_left = 6
        self.locked = False

        self.info_label = Label(text="Enter your password:", font_size=20)
        self.add_widget(self.info_label)

        self.input_field = TextInput(password=True, multiline=False, font_size=18,
                                     hint_text="Password")
        self.add_widget(self.input_field)

        self.submit_button = Button(text="Submit", size_hint=(1, 0.4), font_size=18)
        self.submit_button.bind(on_press=self.check_password)
        self.add_widget(self.submit_button)

        self.status_label = Label(text="", font_size=16)
        self.add_widget(self.status_label)

    def check_password(self, instance):
        if self.locked:
            self.status_label.text = "Wait 3 seconds before trying again."
            return

        user_input = self.input_field.text.strip()
        if not user_input.isdigit():
            self.status_label.text = "Digits only. Try again."
            return

        if user_input != self.correct_password:
            self.trials_left -= 1
            if self.trials_left == 0:
                self.status_label.text = "Trials exceeded! Wait 3 seconds..."
                self.locked = True
                self.submit_button.disabled = True
                Clock.schedule_once(self.reset_trials, 3)
            else:
                self.status_label.text = f"Wrong password. {self.trials_left} trials left."
        else:
            self.status_label.text = "Correct! You have been authenticated."
            self.submit_button.disabled = True
            self.input_field.disabled = True

    def reset_trials(self, dt):
        self.trials_left = 6
        self.status_label.text = "You can try again. Enter your password:"
        self.locked = False
        self.submit_button.disabled = False


class PasswordCheckerApp(App):
    def build(self):
        return PasswordApp()


if __name__ == '__main__':
    PasswordCheckerApp().run()