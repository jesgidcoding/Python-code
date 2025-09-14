import os
os.environ["KIVY_GL_BACKEND"] = "angle_sdl2"

from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from math import *
from statistics import mean, median
from collections import Counter


def calculate_mode(data):
    freq = Counter(data)
    max_count = max(freq.values())
    modes = [k for k, v in freq.items() if v == max_count]
    if max_count == 1 or len(modes) > 1:
        return None
    return modes[0]


class CalculatorLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', **kwargs)

        self.options = Spinner(
            text='Select Calculation',
            values=('Simple Math', 'Trigonometric', 'Permutation/Combination', 'Factorial', 'Ungrouped Statistics'),
            size_hint=(1, None), height=50
        )
        self.options.bind(text=self.update_fields)
        self.add_widget(self.options)

        self.input_area = BoxLayout(orientation='vertical', size_hint_y=None)
        self.input_area.bind(minimum_height=self.input_area.setter('height'))

        self.scroll = ScrollView(size_hint=(1, 1))
        self.scroll.add_widget(self.input_area)
        self.add_widget(self.scroll)

        self.result_label = Label(size_hint_y=None, height=80)
        self.add_widget(self.result_label)

        self.calc_button = Button(text='Calculate', size_hint_y=None, height=50)
        self.calc_button.bind(on_press=self.calculate)
        self.add_widget(self.calc_button)

        self.inputs = []

    def clear_inputs(self):
        self.input_area.clear_widgets()
        self.inputs.clear()

    def add_input_field(self, hint):
        ti = TextInput(hint_text=hint, multiline=False, size_hint_y=None, height=40)
        self.input_area.add_widget(ti)
        self.inputs.append(ti)

    def update_fields(self, spinner, text):
        self.clear_inputs()
        if text == 'Simple Math':
            self.add_input_field('First number')
            self.add_input_field('Operator (+, -, *, /, ^, sqrt, cbrt)')
            self.add_input_field('Second number')
        elif text == 'Trigonometric':
            self.add_input_field('Trig Function (sin, cos, tan, log)')
            self.add_input_field('Angle or Value')
            self.add_input_field('Inverse? (yes/no)')
        elif text == 'Permutation/Combination':
            self.add_input_field('Type (p or c)')
            self.add_input_field('First number (n)')
            self.add_input_field('Second number (r)')
        elif text == 'Factorial':
            self.add_input_field('Number')
        elif text == 'Ungrouped Statistics':
            self.add_input_field('Enter numbers separated by commas')

    def calculate(self, instance):
        choice = self.options.text
        try:
            if choice == 'Simple Math':
                a = float(self.inputs[0].text)
                op = self.inputs[1].text.strip()
                b = float(self.inputs[2].text)

                if op == '+':
                    result = a + b
                elif op == '-':
                    result = a - b
                elif op == '*':
                    result = a * b
                elif op == '/':
                    result = a / b
                elif op == '^':
                    result = a ** b
                elif op == 'sqrt':
                    result = a * sqrt(b)
                elif op == 'cbrt':
                    result = a * pow(b, 1 / 3)
                else:
                    raise ValueError("Invalid operator.")
                self.result_label.text = f"Result: {result}"

            elif choice == 'Trigonometric':
                trig = self.inputs[0].text.strip().lower()
                number = float(self.inputs[1].text)
                inverse = self.inputs[2].text.strip().lower()

                if inverse == 'yes':
                    if trig == 'sin':
                        result = asin(number) * (180 / pi)
                    elif trig == 'cos':
                        result = acos(number) * (180 / pi)
                    elif trig == 'tan':
                        result = atan(number) * (180 / pi)
                    else:
                        raise ValueError("Invalid trig function for inverse.")
                else:
                    radians_val = radians(number)
                    if trig == 'sin':
                        result = sin(radians_val)
                    elif trig == 'cos':
                        result = cos(radians_val)
                    elif trig == 'tan':
                        result = tan(radians_val)
                    elif trig == 'log':
                        result = log10(number)
                    else:
                        raise ValueError("Invalid trig function.")
                self.result_label.text = f"{trig}({number}) = {result:.5f}"

            elif choice == 'Permutation/Combination':
                typ = self.inputs[0].text.strip().lower()
                n = int(self.inputs[1].text)
                r = int(self.inputs[2].text)

                if typ == 'p':
                    result = factorial(n) / factorial(n - r)
                    self.result_label.text = f"{n} P {r} = {result:.2f}"
                elif typ == 'c':
                    result = factorial(n) / (factorial(r) * factorial(n - r))
                    self.result_label.text = f"{n} C {r} = {result:.2f}"
                else:
                    raise ValueError("Type must be 'p' or 'c'.")

            elif choice == 'Factorial':
                n = int(self.inputs[0].text)
                result = factorial(n)
                self.result_label.text = f"{n}! = {result}"

            elif choice == 'Ungrouped Statistics':
                data = [float(x.strip()) for x in self.inputs[0].text.split(',') if x.strip()]
                if not data:
                    raise ValueError("No valid numbers entered.")

                m = mean(data)
                med = median(data)
                mod = calculate_mode(data)
                mean_dev = sum(abs(x - m) for x in data) / len(data)
                variance = sum((x - m) ** 2 for x in data) / len(data)
                std_dev = sqrt(variance)

                result_text = f"Mean: {m:.3f}\nMedian: {med:.3f}\n"
                result_text += f"Mode: {mod if mod is not None else 'No unique mode'}\n"
                result_text += f"Mean Deviation: {mean_dev:.3f}\n"
                result_text += f"Standard Deviation: {std_dev:.3f}\nVariance: {variance:.3f}"

                self.show_popup("Statistics Result", result_text)

        except Exception as e:
            self.result_label.text = f"Error: {e}"

    def show_popup(self, title, message):
        popup_layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        popup_layout.add_widget(Label(text=message))
        popup_button = Button(text="Close", size_hint_y=None, height=50)
        popup_layout.add_widget(popup_button)

        popup = Popup(title=title, content=popup_layout, size_hint=(0.9, 0.7))
        popup_button.bind(on_press=popup.dismiss)
        popup.open()


class ScientificCalculatorApp(App):
    def build(self):
        return CalculatorLayout()


if __name__ == '__main__':
    ScientificCalculatorApp().run()