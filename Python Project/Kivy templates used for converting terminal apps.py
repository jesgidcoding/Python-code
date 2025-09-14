import os
os.environ["KIVY_GL_BACKEND"] = "angle_sdl2"

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

class TerminalToGUI(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.padding = 20
        self.spacing = 10

        # Input Label and Text Field
        self.input_label = Label(text="Enter your value:")
        self.add_widget(self.input_label)

        self.user_input = TextInput(multiline=False, input_filter='int')  # or float, etc.
        self.add_widget(self.user_input)

        # Button to trigger logic
        self.submit_btn = Button(text="Submit")
        self.submit_btn.bind(on_press=self.process_input)
        self.add_widget(self.submit_btn)

        # Output Display
        self.output_label = Label(text="Output will appear here.")
        self.add_widget(self.output_label)

    def process_input(self, instance):
        try:
            # Fetch and convert input
            user_value = int(self.user_input.text)

            # Example logic (replace with your logic)
            result = user_value ** 2  # square the number as demo

            # Display result
            self.output_label.text = f"Square: {result}"
        except ValueError:
            self.output_label.text = "Please enter a valid number."

class MyApp(App):
    def build(self):
        return TerminalToGUI()

if __name__ == '__main__':
    MyApp().run()