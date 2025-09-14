import os
os.environ["KIVY_GL_BACKEND"] = "angle_sdl2"

from kivy.app import App
from kivy.clock import Clock
from kivy.animation import Animation
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.widget import Widget
from kivy.uix.dropdown import DropDown
from kivy.properties import NumericProperty
from kivy.graphics import Color, RoundedRectangle,PushMatrix, PopMatrix, Scale

from math import *
from statistics import mean, median
from collections import Counter
from fractions import Fraction
from decimal import Decimal
import re

def calculate_mode(data):
    freq = Counter(data)
    max_count = max(freq.values())
    modes = [k for k, v in freq.items() if v == max_count]
    if max_count == 1 or len(modes) > 1:
        return None
    return modes[0]
def cbrt(x):
    return x ** (1.0 / 3)

class AnimatedButton(Button):
    scale = NumericProperty(1)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with self.canvas.before:
            PushMatrix()
            self.scaling = Scale(origin=self.center)
        with self.canvas.after:
            PopMatrix()
        self.bind(pos=self.update_scale_origin, size=self.update_scale_origin, scale=self.apply_scale)

    def on_touch_down(self, touch):
        if self.collide_point(*touch.pos):
            self.animate_bounce()
        return super().on_touch_down(touch)

    def animate_bounce(self):
        anim = Animation(scale=1.1, duration=0.05) + Animation(scale=1.0, duration=0.05)
        anim.start(self)

    def update_scale_origin(self, *args):
        self.scaling.origin = self.center

    def apply_scale(self, *args):
        self.scaling.x = self.scale
        self.scaling.y = self.scale

class CalculatorLayout(FloatLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.history_visible = False
        self.main_layout = BoxLayout(
            orientation='vertical',
            padding=5,
            spacing=5,
            size_hint=(1, 1),
            pos_hint={'x': 0, 'y': 0}
        )

        self.current_mode = 'Trigonometric'
        self.expression = ''
        self.just_solved = False
        self.raw_result = None
        self.display_format = "normal"
        self.superscript_mode = False
        self.fraction_stage = 0
        self.fraction_temp = []
        self.expecting_fraction_denominator = False
        self.fraction_display_stage = 0
        self.previous_results = []
        self.ignore_next_ans_press = False
        self._ans_long_pressed = False
        self._ans_touch_time = None
        self.last_result = None
        self.memory = 0
        self.memory_buttons = []
        self.update_memory_button_states(active=False)
        self._flash_message = None

        self.inv_mode = False

        self.safe_env = {
            "sqrt": sqrt,
            "cbrt": cbrt,
            "pow": pow,
            "factorial": factorial,
            "pi": pi,
            "exp": exp,
            "log": log,
            "int": int,
            "float": float,
            "__builtins__": {}
        }

        self.spinner = Spinner(
            text='Advanced Scientific Calculator ...↓',
            values=('Simple Math', 'Trigonometric', 'Permutation/Combination', 'Factorial', 'Ungrouped Statistics'),
            size_hint=(1, None), height=40,
            background_color=(.2, .6, .9, 1), color=(1, 1, 1, 1), font_name="DejaVuSans.ttf"
        )
        self.spinner.bind(text=self.change_mode)
        self.main_layout.add_widget(self.spinner)

        self.result_label = Label(size_hint_y=None, height=30, color=(0.2, 0.8, 0.2, 1),
                                  font_size=16, font_name="DejaVuSans.ttf")

        history_control_row = BoxLayout(orientation='horizontal', size_hint_y=None, height=40, spacing=5)

        self.history_button = Button(
            text="Show history ↓",
            size_hint=(0.75, 1),
            font_name="DejaVuSans.ttf"
        )
        self.history_button.bind(on_press=self.toggle_history)

        self.clear_history_button = Button(
            text="clear history",
            size_hint=(0.15, 1),
            font_name="DejaVuSans.ttf",
            background_color=(1, 0.2, 0.2, 1),
            color=(1, 1, 1, 1),
            font_size=16
        )
        self.clear_history_button.bind(on_press=self.confirm_clear_history)

        history_control_row.add_widget(self.history_button)
        history_control_row.add_widget(self.clear_history_button)
        self.main_layout.add_widget(history_control_row)

        display_row = BoxLayout(orientation='horizontal', size_hint=(1, None), height=45, spacing=5)
        self.display = TextInput(
            text='', halign='right', font_size=24, multiline=False,
            background_color=(0.1, 0.1, 0.1, 0.1), foreground_color=(1, 1, 1, 1),
            cursor_color=(1, 0.5, 0, 1), font_name="DejaVuSans.ttf"
        )
        display_row.add_widget(self.display)
        self.main_layout.add_widget(display_row)

        self.sig_fig_button = Button(text="S.F",
                                     font_size=11,
                                     size_hint=(None, None),
                                     size=(55, 35),
                                     background_color=(.2, .6, .8, 1),
                                     color="yellow",
                                     font_name="DejaVuSans.ttf")
        self.sig_fig_button.bind(on_press=self.apply_significant_figures)

        self.dec_place_button = Button(text="D.P",
                                       font_size=11,
                                       size_hint=(None, None),
                                       size=(55, 35),
                                       background_color=(.2, .6, .8, 1),
                                       color="yellow",
                                       font_name="DejaVuSans.ttf")
        self.dec_place_button.bind(on_press=self.apply_decimal_places)

        self.normal_button = Button(text="reset",
                                    font_size=11,
                                    size_hint=(None, None),
                                    size=(55, 35),
                                    background_color=(.2, .6, .8, 1),
                                    color="yellow",
                                    font_name="DejaVuSans.ttf")
        self.normal_button.bind(on_press=lambda _: self.apply_normal_format())

        self.std_button = Button(text="Std.F",
                                 font_size=11,
                                 size_hint=(None, None),
                                 size=(55, 35),
                                 background_color=(.2, .6, .8, 1),
                                 color="yellow",
                                 font_name="DejaVuSans.ttf")
        self.std_button.bind(on_press=lambda _: self.select_format_option("Standard Form"))

        compact_format_grid = GridLayout(cols=2, spacing=4, size_hint=(None, None), size=(120, 80))
        compact_format_grid.add_widget(self.normal_button)
        compact_format_grid.add_widget(self.std_button)
        compact_format_grid.add_widget(self.sig_fig_button)
        compact_format_grid.add_widget(self.dec_place_button)

        fraction_grid = GridLayout(cols=2, spacing=4, size_hint=(None, None), size=(120, 80))

        self.fraction_toggle_button = Button(
            text="frac", font_size=11, size_hint=(None, None), size=(55, 35),
            background_color=(.2, .6, .8, 1), color="yellow", font_name="DejaVuSans.ttf"
        )
        self.fraction_toggle_button.bind(on_press=self.toggle_fraction_display)
        with self.fraction_toggle_button.canvas.before:
            self.fraction_glow_color = Color(0.6, 0.3, 1, 0)
            self.fraction_glow_rect = RoundedRectangle(
                pos=(self.fraction_toggle_button.x - 3, self.fraction_toggle_button.y - 3),
                size=(self.fraction_toggle_button.width + 6, self.fraction_toggle_button.height + 6),
                radius=[12]
            )

        def update_glow_rect(instance, *args):
            self.fraction_glow_rect.pos = (instance.x - 3, instance.y - 3)
            self.fraction_glow_rect.size = (instance.width + 6, instance.height + 6)

        self.fraction_toggle_button.bind(pos=update_glow_rect, size=update_glow_rect)

        placeholder1 = Button(text="", size_hint=(None, None), size=(55, 35), disabled=True, opacity=0)
        placeholder2 = Button(text="", size_hint=(None, None), size=(55, 35), disabled=True, opacity=0)
        placeholder3 = Button(text="", size_hint=(None, None), size=(55, 35), disabled=True, opacity=0)

        fraction_grid.add_widget(self.fraction_toggle_button)
        fraction_grid.add_widget(placeholder1)
        fraction_grid.add_widget(placeholder2)
        fraction_grid.add_widget(placeholder3)

        memory_grid = GridLayout(cols=2, spacing=4, size_hint=(None, None), size=(120, 80))

        memory_labels = ['M+', 'M-', 'MR', 'MC']
        for label in memory_labels:
            btn = Button(
                text=label,
                font_size=11,
                size_hint=(None, None),
                size=(55, 35),
                background_color=(.2, .6, .8, 1),
                color="yellow",
                font_name="DejaVuSans.ttf"
            )
            if label in ['M+', 'M-', 'MC', 'MR']:
                self.memory_buttons.append(btn)

            btn.bind(on_press=self.on_memory_button_press)
            memory_grid.add_widget(btn)

        memory_right_align = BoxLayout(
            orientation='horizontal',
            size_hint=(1, 1),
            padding=(0, 0, 5, 0)
        )
        memory_right_align.add_widget(Widget())
        memory_right_align.add_widget(memory_grid)

        format_row = BoxLayout(orientation='horizontal', spacing=10, size_hint_y=None, height=85)
        format_row.add_widget(compact_format_grid)
        format_row.add_widget(fraction_grid)
        format_row.add_widget(memory_right_align)

        self.main_layout.add_widget(format_row)

        self.sig_fig_digits = 0
        self.dec_places_digits = 0

        self.main_layout.add_widget(Widget(size_hint_y=None, height=15))

        self.button_grid = GridLayout(cols=5, spacing=3, size_hint=(1, 1))
        self.main_layout.add_widget(self.button_grid)

        self.build_buttons()
        self.update_format_buttons_state()

        self.add_widget(self.main_layout)

        self.history_layout = GridLayout(cols=1, spacing=5, size_hint_y=None)
        self.history_layout.bind(minimum_height=self.history_layout.setter('height'))

        self.history_scroll = ScrollView(
            size_hint=(1, None),
            height=0,
            y=0
        )
        self.history_scroll.add_widget(self.history_layout)
        self.history_scroll.opacity = 0
        self.history_scroll.disabled = True

        with self.history_scroll.canvas.before:
            Color(0.1, 0.1, 0.1, 1)
            self.history_bg = RoundedRectangle(pos=self.history_scroll.pos, size=self.history_scroll.size, radius=[8])

        def update_history_bg(*_):
            self.history_bg.pos = self.history_scroll.pos
            self.history_bg.size = self.history_scroll.size

        self.history_scroll.bind(pos=update_history_bg, size=update_history_bg)

        self.add_widget(self.history_scroll)

        self.raw_result = None
        self.display_format = "normal"

    def toggle_history(self, instance):
        self.history_visible = not getattr(self, 'history_visible', False)
        scroll_height = 300

        if self.history_visible:
            self.history_button.text = "Hide history ↑"
            self.history_scroll.disabled = False
            self.history_scroll.y = self.history_button.y
            anim = Animation(y=self.history_button.y - scroll_height, height=scroll_height, opacity=1, duration=0.3)
            anim.start(self.history_scroll)
        else:
            self.history_button.text = "Show history ↓"

            def hide_scroll(*_):
                self.history_scroll.disabled = True
                self.history_visible = False
                self.history_scroll.opacity = 0

            anim = Animation(y=self.history_button.y, height=0, opacity=0, duration=0.3)
            anim.bind(on_complete=hide_scroll)
            anim.start(self.history_scroll)

    def change_mode(self, spinner, mode):
        self.current_mode = mode
        self.expression = ''
        self.display.text = ''
        self.result_label.text = ''
        self.raw_result = None
        self.just_solved = False
        self.sig_fig_digits = 0
        self.dec_places_digits = 0
        self.sig_fig_button.text = "S.F"
        self.dec_place_button.text = "D.P"
        self.update_format_buttons_state()
        self.set_active_format_button(None)
        self.build_buttons()

    def build_buttons(self):
        self.button_grid.clear_widgets()

        if self.current_mode == 'Simple Math':
            layout = [
                ['Exp', 'eˣ', '(', ')', 'x⁻¹', 'C', '⌫'],
                ['Mod', 'π', '³√', '7', '8', '9', '÷'],
                ['Dms', 'aᵇ⁄c', '√', '4', '5', '6', '×'],
                ['In', '^', '%', '1', '2', '3', '-'],
                ['Ans', '', '!', '.', '0', '=', '+']
            ]
            cols = 7
        elif self.current_mode == 'Trigonometric':
            layout = [
                ['sin(', '', 'INV', '', 'C', '⌫'],
                ['cos(', 'log₁₀A', '7', '8', '9', '+'],
                ['tan(', 'logᵦA', '4', '5', '6', '-'],
                ['π', '', '1', '2', '3', '/'],
                ['Ans', '.', '(', '0', ')', '=']
            ]
            cols = 6
        elif self.current_mode == 'Permutation/Combination':
            layout = [
                ['n', 'r', 'P', 'C'],
                ['0', '1', '2', '3'],
                ['4', '5', '6', '7'],
                ['8', '9', '=', '']
            ]
            cols = 4
        elif self.current_mode == 'Factorial':
            layout = [
                ['0', '1', '2', '3'],
                ['4', '5', '6', '7'],
                ['8', '9', '!', '='],
                ['C']
            ]
            cols = 4
        elif self.current_mode == 'Ungrouped Statistics':
            layout = [
                ['0', '1', '2', '3'],
                ['4', '5', '6', '7'],
                ['8', '9', ',', 'C'],
                ['=']
            ]
            cols = 4

        self.button_grid.cols = cols
        for row in layout:
            for label in row:
                btn = AnimatedButton(
                    text=label,
                    size_hint=(1, None),
                    height=50,
                    color="yellow",
                    background_color="blue",
                    font_name="DejaVuSans.ttf"
                )

                if label == "Ans":
                    self.ans_button = btn
                    btn.bind(on_touch_down=self.ans_touch_down,
                             on_touch_up=self.ans_touch_up)

                if label.isdigit():
                    with btn.canvas.before:
                        Color(0, 1, 1, 0.4)
                        btn._glow_rect = RoundedRectangle(
                            pos=(btn.x - 3, btn.y - 3),
                            size=(btn.width + 6, btn.height + 6),
                            radius=[15]
                        )

                    def update_glow_rect(instance, *args):
                        if hasattr(instance, '_glow_rect'):
                            instance._glow_rect.pos = (instance.x - 3, instance.y - 3)
                            instance._glow_rect.size = (instance.width + 6, instance.height + 6)
                    btn.bind(pos=update_glow_rect, size=update_glow_rect)

                if label == 'sin(':
                    self.sin_button = btn
                elif label == 'cos(':
                    self.cos_button = btn
                elif label == 'tan(':
                    self.tan_button = btn
                elif label == 'INV':
                    self.inv_button = btn
                    btn.bind(on_press=self.toggle_inverse_mode)

                    with btn.canvas.before:
                        self.inv_glow_color = Color(1, 1, 1, 0)
                        self.inv_glow_rect = RoundedRectangle(
                            pos=(btn.x - 3, btn.y - 3),
                            size=(btn.width + 6, btn.height + 6),
                            radius=[12]
                        )

                    def update_glow_rect(instance, *args):
                        self.inv_glow_rect.pos = (instance.x - 3, instance.y - 3)
                        self.inv_glow_rect.size = (instance.width + 6, instance.height + 6)

                    btn.bind(pos=update_glow_rect, size=update_glow_rect)
                    self.button_grid.add_widget(btn)
                    continue

                btn.bind(on_press=self.on_button_press)
                self.button_grid.add_widget(btn)

    def on_button_press(self, instance):
        self.auto_close_history_if_visible()
        text = instance.text
        if self._flash_message and self.display.text == self._flash_message:
            self.display.text = ''
            self.expression = ''
            self._flash_message = None
            self.display.cursor = (0, 0)
            self.just_solved = False
        self.display.text = self.display.text.strip()
        if self.display.text in ['', '=']:
            self.display.cursor = (0, 0)
        self.reset_to_raw_result()

        if text == 'C':
            self.expression = ''
            self.display.text = ''
            self.result_label.text = ''
            self.just_solved = False
            self.sig_fig_digits = 0
            self.dec_places_digits = 0
            self.sig_fig_button.text = "S.F"
            self.dec_place_button.text = "D.P"
            self.fraction_stage = 0
            self.fraction_temp = []
            self.expecting_fraction_denominator = False
            self.update_format_buttons_state()
            self.set_active_format_button(None)
            self.superscript_mode = False
            self.update_display_superscript_highlight()

        elif text == '=':
            self.fraction_stage = 0
            self.fraction_temp = []
            self.expecting_fraction_denominator = False
            self.evaluate_expression()
            self.superscript_mode = False
            self.update_display_superscript_highlight()

        elif text == 'π':
            self.display.insert_text("π")
            self.expression += "π"

        elif text == '%':
            cursor_index = self.display.cursor_index()
            self.display.text = self.display.text[:cursor_index] + '%' + self.display.text[cursor_index:]
            self.display.cursor = (cursor_index + 1, 0)
            self.expression = self.display.text
            return

        elif text == 'Mod':
            cursor_index = self.display.cursor_index()
            self.display.text = self.display.text[:cursor_index] + ' Mod ' + self.display.text[cursor_index:]
            self.display.cursor = (cursor_index + 5, 0)
            self.expression = self.display.text.replace(' Mod ', '%')
            return

        elif text == '^':
            self.superscript_mode = True
            self.update_display_superscript_highlight()
            return

        elif text == 'Dms':
            try:
                value = float(eval(self.expression, self.safe_env))
                dms_result = self.to_dms(value)
                self.display.text = dms_result
                self.expression = ''
            except Exception as e:
                self.display.text = f"Error: {str(e)}"
                self.expression = ''
            return

        elif text == 'eˣ':
            cursor_index = self.display.cursor_index()
            self.display.text = self.display.text[:cursor_index] + 'e' + self.display.text[cursor_index:]
            self.expression = self.display.text
            self.display.cursor = (cursor_index + 1, 0)
            self.superscript_mode = True
            self.update_display_superscript_highlight()
            return

        elif text == 'aᵇ⁄c':
            cursor_index = self.display.cursor_index()
            current_text = self.display.text
            textinput = self.display

            if self.fraction_stage == 0:
                match = re.search(r'(\d+)$', current_text[:cursor_index])
                if match:
                    num = match.group(1)
                    start = match.start(1)
                    before = current_text[:start]
                    after = current_text[cursor_index:]
                    sup = ''.join(self.get_superscript(c) for c in num)
                    new_text = before + sup + '⁄' + after
                    self.fraction_temp = [num]
                    textinput.text = new_text
                    textinput.cursor = (len(before + sup + '⁄'), 0)
                    self.fraction_stage = 1
                    self.expecting_fraction_denominator = True
                else:
                    sup = ''
                    new_text = current_text[:cursor_index] + sup + '⁄' + current_text[cursor_index:]
                    textinput.text = new_text
                    textinput.cursor = (cursor_index + 1, 0)
                    self.fraction_stage = 1
                    self.expecting_fraction_denominator = True
            elif self.fraction_stage == 1:
                cursor_index = textinput.cursor_index()

                matches = list(re.finditer(r'([⁰¹²³⁴⁵⁶⁷⁸⁹]+)⁄([₀₁₂₃₄₅₆₇₈₉]+)', current_text))

                target_match = None
                for m in reversed(matches):
                    if m.start() < cursor_index:
                        target_match = m
                        break

                if target_match:
                    sup = target_match.group(1)
                    sub = target_match.group(2)
                    normal = ''.join(self.reverse_superscript(c) for c in sup)
                    new_sup = ''.join(self.get_superscript(self.reverse_subscript(c)) for c in sub)
                    before = current_text[:target_match.start()]
                    after = current_text[target_match.end():]
                    new_text = before + f"{normal}{new_sup}⁄" + after
                    textinput.text = new_text
                    textinput.cursor = (len(before + f"{normal}{new_sup}⁄"), 0)
                    self.fraction_temp.append(self.reverse_subscript(sub))
                    self.fraction_stage = 2
                    self.expecting_fraction_denominator = True
                if target_match:
                    sup = target_match.group(1)
                    sub = target_match.group(2)
                    normal = ''.join(self.reverse_superscript(c) for c in sup)
                    new_sup = ''.join(self.get_superscript(self.reverse_subscript(c)) for c in sub)
                    new_text = current_text.replace(f"{sup}⁄{sub}", f"{normal}{new_sup}⁄")
                    textinput.text = new_text
                    textinput.cursor = (len(new_text), 0)
                    self.fraction_temp.append(self.reverse_subscript(sub))
                    self.fraction_stage = 2
                    self.expecting_fraction_denominator = True

        elif text == 'In':
            cursor_index = self.display.cursor_index()
            self.display.text = self.display.text[:cursor_index] + 'In()' + self.display.text[cursor_index:]
            self.display.cursor = (cursor_index + 3, 0)
            self.expression = self.display.text
            return

        elif text == "x⁻¹":
            try:
                expr = self.expression.strip()
                if not expr and self.display.text.startswith('= '):
                    expr = self.display.text[2:].strip()
                if not expr:
                    raise ValueError("No input to invert.")

                expr = expr.replace(' ', '').replace(',', '')

                expr = self.convert_superscripts_to_powers(expr)

                safe_env = {
                    "__builtins__": {},
                    "sqrt": sqrt,
                    "cbrt": cbrt,
                    "factorial": factorial,
                    "pi": pi,
                    "pow": pow,
                    "int": int,
                    "float": float
                }

                value = eval(expr, self.safe_env)
                result = 1 / value

                self.raw_result = result
                self.display_format = "normal"

                formatted = self.format_number(result)
                self.result_label.text = f"Result: {formatted}"
                self.display.text = "= " + formatted
                self.expression = ''
                self.just_solved = True

                self.add_to_history(f"x⁻¹({value}) = {result}")
                self.update_format_buttons_state()
                self.set_active_format_button(None)

            except Exception as e:
                self.result_label.text = f"Error: {e}"
                self.expression = ''
                self.display.text = ''
                self.raw_result = None

        elif text == "⌫":
            def handle_backspace(dt):
                cursor_index = self.display.cursor_index()
                textinput = self.display
                if self.display_format == "standard" and self.raw_result is not None:
                    textinput.text = str(self.raw_result)
                    self.display_format = "normal"
                    self.just_solved = False
                    cursor_index = len(textinput.text)
                    textinput.cursor = (cursor_index, 0)
                    self.expression = textinput.text
                    return
                if self.just_solved:
                    if textinput.text.startswith('= '):
                        textinput.text = textinput.text[2:]
                        self.expression = textinput.text
                        cursor_index = max(0, cursor_index - 2)
                    self.just_solved = False
                    self.sig_fig_digits = 0
                    self.dec_places_digits = 0
                    self.sig_fig_button.text = "S.F"
                    self.dec_place_button.text = "D.P"
                    self.update_format_buttons_state()
                    self.set_active_format_button(None)

                if cursor_index > 0:
                    new_text = textinput.text[:cursor_index - 1] + textinput.text[cursor_index:]
                    textinput.text = new_text
                    textinput.cursor = (cursor_index - 1, 0)
                    self.expression = new_text

            Clock.schedule_once(handle_backspace, 0.01)

        elif text == 'Ans':
            return

        elif text == 'Exp':
            cursor_index = self.display.cursor_index()
            self.display.text = self.display.text[:cursor_index] + 'E' + self.display.text[cursor_index:]
            self.expression = self.display.text
            self.display.cursor = (cursor_index + 1, 0)
            self.superscript_mode = True
            self.update_display_superscript_highlight()
            return

        elif text in ['sin(', 'cos(', 'tan(', 'sin⁻¹(', 'cos⁻¹(', 'tan⁻¹(']:
            cursor_index = self.display.cursor_index()
            before_disp = self.display.text[:cursor_index]
            after_disp = self.display.text[cursor_index:]
            before_expr = self.expression[:cursor_index]
            after_expr = self.expression[cursor_index:]
            func_map = {
                'sin(': ('sin(', 'sin('),
                'cos(': ('cos(', 'cos('),
                'tan(': ('tan(', 'tan('),
                'sin⁻¹(': ('asin(', 'sin⁻¹('),
                'cos⁻¹(': ('acos(', 'cos⁻¹('),
                'tan⁻¹(': ('atan(', 'tan⁻¹('),
            }
            func_backend, func_display = func_map[text]
            self.display.text = before_disp + func_display + ")" + after_disp
            self.display.cursor = (cursor_index + len(func_display), 0)
            self.expression = before_expr + func_backend + ")" + after_expr
            return

        else:
            def handle_insert(dt):
                self.reset_to_raw_result()
                cursor_index = self.display.cursor_index()
                textinput = self.display
                current_text = textinput.text

                if self.just_solved:
                    if current_text.startswith('= '):
                        current_text = current_text[2:]
                    self.just_solved = False

                    if text in ['√', '³√']:
                        new_text = f"{text}({current_text})"
                        textinput.text = new_text
                        textinput.cursor = (len(text) + 1, 0)
                        self.expression = new_text
                        return

                text_before = current_text[:cursor_index]
                text_after = current_text[cursor_index:]
                if self.expecting_fraction_denominator and text.isdigit():
                    sub = self.get_subscript(text)
                    new_text = text_before + sub + text_after
                    textinput.text = new_text
                    textinput.cursor = (cursor_index + 1, 0)
                    self.expression = new_text
                    return

                if text in ['√', '³√']:
                    symbol = text
                    match = re.search(r'\d+\.?\d*$', text_before)
                    if match:
                        start = match.start()
                        number = match.group()
                        text_before = text_before[:start]
                        wrapped = f"{symbol}({number})"
                        new_text = text_before + wrapped + text_after
                        cursor_pos = len(text_before) + len(wrapped)
                    else:
                        wrapped = f"{symbol}()"
                        new_text = text_before + wrapped + text_after
                        cursor_pos = len(text_before) + len(symbol) + 1

                    textinput.text = new_text
                    textinput.cursor = (cursor_pos, 0)
                    self.expression = new_text
                    return

                if self.superscript_mode:
                    if text.isdigit() or text == '.':
                        insert_text = self.get_superscript(text)
                    elif text in ['-', '+']:
                        if text_before and text_before[-1] not in '⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺·':
                            insert_text = self.get_superscript(text)
                        else:
                            self.superscript_mode = False
                            self.update_display_superscript_highlight()
                            insert_text = text
                    else:
                        self.superscript_mode = False
                        self.update_display_superscript_highlight()
                        insert_text = text
                elif text == '.':
                    last_token = re.split(r'[+\-×÷^(),]', text_before)[-1]
                    if '.' in last_token:
                        return
                    insert_text = '0.' if not text_before or text_before[-1] in '+-×÷^(' else '.'
                elif text == '^':
                    self.superscript_mode = True
                    return
                else:
                    insert_text = text

                if text in ['+', '-', '×', '÷', '^']:
                    self.fraction_stage = 0
                    self.fraction_temp = []
                    self.expecting_fraction_denominator = False

                new_text = text_before + insert_text + text_after
                textinput.text = new_text
                textinput.cursor = (cursor_index + len(insert_text), 0)
                self.expression = new_text
                Clock.schedule_once(lambda dt: self.update_format_buttons_state(), 0.01)

            Clock.schedule_once(handle_insert, 0.01)

    def evaluate_expression(self):
        try:
            self.reset_to_raw_result()
            expr = self.expression.strip()

            if 'Ans' in expr and self.raw_result is not None:
                expr = expr.replace('Ans', str(self.raw_result))

            if not expr or expr.startswith('='):
                return

            if self.current_mode == 'Simple Math':
                expr = expr.replace(' ', '').replace(',', '')

                def replace_all_fractions(text):
                    pattern = re.compile(r'(?:(\d+))?([⁰¹²³⁴⁵⁶⁷⁸⁹]+)⁄([₀₁₂₃₄₅₆₇₈₉]+)')

                    def repl(match):
                        whole = match.group(1)
                        sup = match.group(2)
                        sub = match.group(3)

                        numerator = ''.join(self.reverse_superscript(c) for c in sup)
                        denominator = ''.join(self.reverse_subscript(c) for c in sub)

                        if whole:
                            return f"({whole} + ({numerator}/{denominator}))"
                        else:
                            return f"({numerator}/{denominator})"

                    return pattern.sub(repl, text)

                expr = replace_all_fractions(expr)
                expr = re.sub(r'(?<=[⁰¹²³⁴⁵⁶⁷⁸⁹₀₁₂₃₄₅₆₇₈₉])(?=[(a-zA-Zπ])', '*', expr)
                expr = self.convert_superscripts_to_powers(expr)

                original_expr = self.display.text.strip()
                if original_expr.startswith('='):
                    original_expr = original_expr[2:].strip()

                expr = expr.replace('^', '**')
                expr = expr.replace('³√(', 'cbrt(').replace('√(', 'sqrt(')
                expr = expr.replace('÷', '/')
                expr = expr.replace('×', '*')
                expr = expr.replace('√', 'sqrt')
                expr = expr.replace('In(', 'log(')

                expr = re.sub(r'(\d+(\.\d+)?)%(?!\d)', r'(\1/100)', expr)
                expr = re.sub(r'(\d)(π)', r'\1*\2', expr)
                expr = re.sub(r'(π)(\d)', r'\1*\2', expr)

                expr = expr.replace('π', 'pi')
                expr = expr.replace('Mod', '%')

                expr = self.convert_exp_superscript(expr)
                expr = re.sub(r'(\d+)e(?=[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺])', r'\1*exp(1)', expr)
                expr = re.sub(r'\be(?=[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺])', 'exp(1)', expr)
                expr = re.sub(r'(?<![A-Za-z0-9_])e(?![A-Za-z0-9_])', 'exp(1)', expr)
                expr = self.convert_superscripts_to_powers(expr)
                expr = re.sub(r'(\d+)√(\d+(\.\d+)?)', r'(\2)**(1/(\1))', expr)
                expr = re.sub(r'aᵇ⁄c\(([^,]+),([^)]+)\)', r'(\1)**(1/(\2))', expr)
                original_expr = self.expression

                def cbrt(x):
                    return x ** (1.0 / 3)

                expr = re.sub(r'\b(\d+(\.\d+)?|\([^\)]+\))!', r'factorial(\1)', expr)

                open_parens = expr.count('(')
                close_parens = expr.count(')')

                if open_parens > close_parens:
                    expr += ')' * (open_parens - close_parens)

                original_expr = self.display.text.strip()
                if original_expr.startswith('='):
                    original_expr = original_expr[2:].strip()

                try:
                    result = eval(expr, self.safe_env)
                except ZeroDivisionError:
                    self.display.text = "Cannot divide by zero"
                    self.expression = ''
                    return
                except ValueError:
                    self.display.text = "Math Error"
                    self.expression = ''
                    return
                except Exception as e:
                    self.display.text = f"Error: {str(e)}"
                    self.expression = ''
                    return

                self.last_result = result
                self.raw_result = result
                self.update_memory_button_states(active=True)
                self.display_format = "normal"
                self.display.text = self.format_result(result)
                self.expression = ''

                self.previous_results.append(result)
                if len(self.previous_results) > 10:
                    self.previous_results.pop(0)
                formatted = self.format_number(result)
                self.result_label.text = f"Result: {formatted}"
                self.display.text = "= " + formatted
                self.pop_display()
                self.just_solved = True
                self.expression = ''
                self.superscript_mode = False

                pretty_expr = self.convert_powers_to_superscript(original_expr)
                self.add_to_history(f"{pretty_expr} = {formatted}")
                self.update_format_buttons_state()

            elif self.current_mode == 'Trigonometric':
                expr = self.expression.strip()
                expr = re.sub(r'\basin\(', 'degrees(asin(', expr)
                expr = re.sub(r'\bacos\(', 'degrees(acos(', expr)
                expr = re.sub(r'\batan\(', 'degrees(atan(', expr)
                expr = re.sub(r'\bsin\(', 'sin(radians(', expr)
                expr = re.sub(r'\bcos\(', 'cos(radians(', expr)
                expr = re.sub(r'\btan\(', 'tan(radians(', expr)
                expr = expr.replace('log', 'log10(')
                open_parens = expr.count('(')
                close_parens = expr.count(')')
                expr += ')' * (open_parens - close_parens)

                result = eval(expr, {
                    "sin": sin, "cos": cos, "tan": tan,
                    "asin": asin, "acos": acos, "atan": atan,
                    "radians": radians, "degrees": degrees, "log10": log10,
                    "__builtins__": {}
                })

                self.result_label.text = f"Result: {result:.5f}"
                self.display.text = "= " + str(result)
                self.just_solved = True
                self.expression = str(result)

            elif self.current_mode == 'Permutation/Combination':
                if 'P' in self.expression:
                    parts = self.expression.replace('P', '')
                    n, r = int(parts[0]), int(parts[1])
                    result = factorial(n) / factorial(n - r)
                    self.result_label.text = f"{n} P {r} = {result:.2f}"
                elif 'C' in self.expression:
                    parts = self.expression.replace('C', '')
                    n, r = int(parts[0]), int(parts[1])
                    result = factorial(n) / (factorial(r) * factorial(n - r))
                    self.result_label.text = f"{n} C {r} = {result:.2f}"
                else:
                    raise ValueError("Invalid P or C input")

            elif self.current_mode == 'Factorial':
                expr = self.expression.strip().replace('!', '')
                if not expr.isdigit():
                    raise ValueError("Invalid input for factorial.")
                n = int(expr)
                result = factorial(n)
                self.result_label.text = f"{n}! = {result}"
                self.display.text = "= " + str(result)
                self.expression = str(result)

            elif self.current_mode == 'Ungrouped Statistics':
                data = [float(x.strip()) for x in self.expression.split(',') if x.strip()]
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
                self.expression = ""

        except Exception as e:
            self.display.text = f"Error: {e}"
            self.result_label.text = "Error"
            self.expression = ""

    def show_popup(self, title, message):
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        layout.add_widget(Label(text=message))
        close_btn = Button(text='Close', size_hint_y=None, height=50)
        layout.add_widget(close_btn)
        popup = Popup(title=title, content=layout, size_hint=(0.9, 0.7))
        close_btn.bind(on_press=popup.dismiss)
        popup.open()

    def on_history_tap(self, instance, touch):
        if instance.collide_point(*touch.pos):
            history_text = instance.text
            if '=' in history_text:
                parts = history_text.split('=')
                expr = parts[0].strip()
                result = parts[1].strip()

                self.display.text = "= " + result
                self.result_label.text = f"Result: {result}"
                self.raw_result = float(result) if self.is_number(result) else None
                self.just_solved = True
                self.expression = ''
                self.update_format_buttons_state()

                with instance.canvas.before:
                    instance._tap_glow = Color(0.8, 0.9, 1, 1)
                    instance._tap_rect = RoundedRectangle(pos=instance.pos, size=instance.size, radius=[10])

                def update_glow_rect(*args):
                    instance._tap_rect.pos = instance.pos
                    instance._tap_rect.size = instance.size

                instance.bind(pos=update_glow_rect, size=update_glow_rect)

                fade = Animation(a=0, duration=0.5)
                fade.bind(on_complete=lambda *a: instance.canvas.before.clear())
                fade.start(instance._tap_glow)

                if self.history_visible:
                    def hide_scroll(*_):
                        self.history_scroll.disabled = True
                        self.history_scroll.opacity = 0
                        self.history_visible = False
                        self.history_button.text = "Show history ↓"

                    anim = Animation(y=self.history_button.y, height=0, duration=0.3)
                    anim.bind(on_complete=hide_scroll)
                    anim.start(self.history_scroll)

    def add_to_history(self, text):
        hist_label = Label(
            text=text,
            size_hint_y=None,
            height=40,
            halign='right',
            valign='middle',
            color=(0.95, 0.95, 0.95, 0),
            font_name="DejaVuSans.ttf"
        )
        hist_label.bind(on_touch_down=self.on_history_tap)

        anim_label = Animation(color=(0.95, 0.95, 0.95, 1), duration=0.4)
        anim_label.start(hist_label)

        divider = Widget(size_hint_y=None, height=4)
        with divider.canvas:
            divider.color_instruction = Color(0.7, 0.7, 0.7, 0)
            divider._line = RoundedRectangle(pos=divider.pos, size=divider.size, radius=[0])

        def update_divider_rect(*args):
            divider._line.pos = divider.pos
            divider._line.size = divider.size

        divider.bind(pos=update_divider_rect, size=update_divider_rect)

        self.history_layout.add_widget(hist_label, index=0)
        self.history_layout.add_widget(divider, index=1)

        Animation(a=1, duration=0.5).start(divider.color_instruction)

        def scroll_to_top(dt):
            self.history_scroll.scroll_y = 1

        Clock.schedule_once(scroll_to_top, 0.05)

    def is_number(self, value):
        try:
            float(value)
            return True
        except:
            return False

    def format_number(self, number):
        try:
            number = float(number)
        except:
            return str(number)

        if self.display_format == "standard":
            return self.to_standard_form(number)

        rounded = f"{number:,.3f}".rstrip('0').rstrip('.')
        return rounded

    def to_standard_form(self, number):
        if number == 0:
            return "0"
        exponent = int(f"{number:.0e}".split('e')[1])
        coeff = number / (10 ** exponent)
        coeff_str = f"{coeff:.3g}"
        superscripts = {'0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴',
                        '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹', '-': '⁻'}
        superscript_exp = ''.join(superscripts.get(c, c) for c in str(exponent))
        return f"{coeff_str} × 10{superscript_exp}"

    def toggle_display_format(self, instance):
        if self.raw_result is None:
            return

        try:
            number = float(self.raw_result)
            if self.display_format == "normal":
                self.display_format = "standard"
                formatted = self.to_standard_form(number)
            else:
                self.display_format = "normal"
                formatted = self.format_number(number)

            self.display.text = "= " + formatted
            self.result_label.text = f"Result: {formatted}"
        except Exception as e:
            self.result_label.text = "Error"

    def convert_to_subscript(self, number):
        subscript_digits = str(number).replace('-', '⁻')
        subscript_map = {
            '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴',
            '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹', '-': '⁻'
        }
        return ''.join(subscript_map[d] for d in subscript_digits)

    def select_format_option(self, selection):

        if self.raw_result is None:
            return
        try:
                number = self.get_current_result()
                if number is None:
                    self.result_label.text = "Error"
                    return

                if selection == "Standard Form":
                    formatted = self.to_standard_form(number)
                    self.set_active_format_button(self.std_button)
                elif selection == "Normal":
                    formatted = self.format_number(number)
                    self.sig_fig_digits = 0
                    self.dec_places_digits = 0
                    self.sig_fig_button.text = "S.F"
                    self.dec_place_button.text = "D.P"
                    self.set_active_format_button(None)
                else:
                    return
                self.display.text = "= " + formatted
                self.result_label.text = f"Result: {formatted}"
        except Exception:
            self.result_label.text = "Error"

    def prompt_for_digits(self, format_type):
        layout = BoxLayout(orientation='vertical', spacing=10, padding=10)
        input_field = TextInput(hint_text="Enter number of digits", multiline=False, input_filter='int')
        layout.add_widget(input_field)
        ok_button = Button(text="Apply", size_hint_y=None, height=40)
        layout.add_widget(ok_button)

        popup = Popup(title=f"{format_type}", content=layout, size_hint=(0.8, 0.4))

        def apply_format(instance):
            try:
                digits = int(input_field.text)
                if digits <= 0:
                    raise ValueError
                number = float(self.raw_result)
                if format_type == "Significant Figures":
                    formatted = f"{number:.{digits}g}"
                else:
                    formatted = f"{number:.{digits}f}".rstrip('0').rstrip(
                        '.') if '.' in f"{number:.{digits}f}" else f"{number:.{digits}f}"
                self.display.text = "= " + formatted
                self.result_label.text = f"Result: {formatted}"
                popup.dismiss()
            except:
                input_field.text = ''

        ok_button.bind(on_press=apply_format)
        popup.open()

    def apply_normal_format(self):
        self.display_format = "normal"
        self.sig_fig_digits = 0
        self.dec_places_digits = 0
        self.set_active_format_button(None)

        self.sig_fig_button.text = "S.F"
        self.dec_place_button.text = "D.P"

        if self.raw_result is not None:
            try:
                number = float(self.raw_result)
                formatted = self.format_number(number)
                self.display.text = "= " + formatted
                self.result_label.text = f"Result: {formatted}"
            except:
                self.result_label.text = "Error"

    def apply_significant_figures(self, instance):
        number = self.get_current_result()
        if number is None:
            self.result_label.text = "Error"
            return

        self.sig_fig_digits += 1
        if self.sig_fig_digits > 10:
            self.sig_fig_digits = 1

        self.dec_places_digits = 0
        self.dec_place_button.text = "D.P"
        self.sig_fig_button.text = f"{self.sig_fig_digits} S.F"

        formatted = f"{number:.{self.sig_fig_digits}g}"

        if "e" in formatted or "E" in formatted:
            formatted = f"{float(formatted):,.{self.sig_fig_digits}f}".rstrip('0').rstrip('.')

        self.display.text = "= " + formatted
        self.result_label.text = f"Result: {formatted}"
        self.set_active_format_button(self.sig_fig_button)

    def apply_decimal_places(self, instance):
        number = self.get_current_result()
        if number is None:
            self.result_label.text = "Error"
            return

        self.dec_places_digits += 1
        if self.dec_places_digits > 10:
            self.dec_places_digits = 1
        self.sig_fig_digits = 0

        self.dec_place_button.text = f"{self.dec_places_digits} D.P"
        self.sig_fig_button.text = "S.F"

        formatted = f"{number:.{self.dec_places_digits}f}".rstrip('0').rstrip('.')
        self.display.text = "= " + formatted
        self.result_label.text = f"Result: {formatted}"
        self.set_active_format_button(self.dec_place_button)

    def get_current_result(self):
        try:
            if self.raw_result is not None:
                return float(self.raw_result)

            expr = self.display.text.strip()
            if expr.startswith('= '):
                expr = expr[2:]
            expr = expr.replace('^', '**')
            expr = expr.replace('√(', 'sqrt(').replace('³√(', 'cbrt(')
            expr = expr.replace(' ', '').replace(',', '')

            expr += ')' * (expr.count('(') - expr.count(')'))

            safe_env = {
                "__builtins__": {},
                "sqrt": sqrt,
                "cbrt": cbrt,
                "pow": pow,
                "pi": pi,
                "factorial": factorial,
                "int": int,
                "float": float
            }

            return float(eval(expr, self.safe_env))
        except:
            return None

    def update_format_buttons_state(self):
        is_active = self.raw_result is not None

        def set_button_state(button, enable):
            button.disabled = not enable
            anim = Animation(opacity=1 if enable else 0.3, duration=0.2)
            anim.start(button)

        set_button_state(self.sig_fig_button, is_active)
        set_button_state(self.dec_place_button, is_active)
        set_button_state(self.std_button, is_active)
        set_button_state(self.normal_button, is_active)
        set_button_state(self.fraction_toggle_button, is_active)

        if hasattr(self, 'ans_button'):
            set_button_state(self.ans_button, is_active)

        for btn in self.memory_buttons:
            set_button_state(btn, is_active)

    def set_active_format_button(self, active_button=None):
        buttons = [self.std_button, self.sig_fig_button, self.dec_place_button, self.normal_button]

        for btn in buttons:
            btn.canvas.before.clear()

            if btn == active_button:
                with btn.canvas.before:
                    Color(1, 1, 0.4, 0.6)
                    btn._glow_rect = RoundedRectangle(
                        pos=(btn.x - 3, btn.y - 3),
                        size=(btn.width + 6, btn.height + 6),
                        radius=[10]
                    )

                def update_glow_rect(*args):
                    if hasattr(btn, '_glow_rect'):
                        btn._glow_rect.pos = (btn.x - 3, btn.y - 3)
                        btn._glow_rect.size = (btn.width + 6, btn.height + 6)

                btn.bind(pos=update_glow_rect, size=update_glow_rect)

                anim = Animation(
                    background_color=(1, 0.5, 0.1, 1),
                    color=(1, 1, 1, 1),
                    size=(60, 40),
                    duration=0.2
                )
            else:
                anim = Animation(
                    background_color=(0.2, 0.6, 0.8, 1),
                    color=(1, 1, 0, 1),
                    size=(55, 35),
                    duration=0.2
                )

            anim.start(btn)

    def reset_to_raw_result(self):
        if self.just_solved and self.raw_result is not None:
            self.expression = str(self.raw_result)
            self.display.text = self.expression
            self.result_label.text = ""
            self.just_solved = False
            self.display_format = "normal"
            self.sig_fig_digits = 0
            self.dec_places_digits = 0
            self.sig_fig_button.text = "S.F"
            self.dec_place_button.text = "D.P"
            self.set_active_format_button(None)
            self.update_format_buttons_state()

    def pop_display(self):
        original_size = self.display.font_size
        self.display.opacity = 0
        anim = Animation(opacity=1, font_size=original_size + 6, duration=0.1) + Animation(font_size=original_size,duration=0.1)
        anim.start(self.display)

    def position_history_scroll(self, *args):
        Clock.schedule_once(self._do_position_history_scroll, 0.01)

    def _do_position_history_scroll(self, *args):
        if not hasattr(self, 'history_button') or not hasattr(self, 'history_scroll'):
            return

        if not hasattr(self, 'history_visible'):
            self.history_visible = False

        if self.history_visible:
            scroll_height = 300
            self.history_scroll.height = scroll_height
            self.history_scroll.y = self.history_button.y - scroll_height

    def convert_powers_to_superscript(self, expr):
        superscripts = {
            '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴',
            '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹', '-': '⁻'
        }

        def replacer(match):
            base = match.group(1)
            exponent = match.group(2)
            sup = ''.join(superscripts.get(ch, ch) for ch in exponent)
            return base + sup

        expr = re.sub(r'(\w+|\([^)]+\))\^([-\d]+)', replacer, expr)
        expr = expr.replace('*', '×')

        return expr

    def convert_exp_superscript(self, expr):
        superscripts = {
            '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4',
            '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9',
            '⁻': '-', '⁺': '+'
        }

        def repl(match):
            base = match.group(1)
            sup = match.group(2)
            converted = ''.join(superscripts.get(c, '') for c in sup)
            return base + 'e' + converted

        return re.sub(r'(\d+)E([⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+)', repl, expr)

    def convert_superscripts_to_powers(self, expr):
        superscripts = {
            '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4',
            '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9',
            '⁻': '-', '⁺': '+', '·': '.'
        }

        def replacer(match):
            base = match.group(1)
            exp = ''.join(superscripts.get(c, '') for c in match.group(2))
            return f"{base}**{exp}"

        return re.sub(r'([a-zA-Zπ]+|\d+|\([^()]+\))([⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺·]+)', replacer, expr)

    def reverse_superscript(self, char):
        rev = {
            '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4',
            '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁻': '-', '·': '.'
        }
        return rev.get(char, '')

    def reverse_subscript(self, char):
        rev = {
            '₀': '0', '₁': '1', '₂': '2', '₃': '3', '₄': '4',
            '₅': '5', '₆': '6', '₇': '7', '₈': '8', '₉': '9'
        }
        return rev.get(char, '')

    def get_superscript(self, char):
        superscript_map = {
            '0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴',
            '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹',
            '+': '⁺', '-': '⁻', '.': '·'
        }
        return superscript_map.get(char, char)

    def get_subscript(self, char):
        subscript_map = {
            '0': '₀', '1': '₁', '2': '₂', '3': '₃', '4': '₄',
            '5': '₅', '6': '₆', '7': '₇', '8': '₈', '9': '₉',
            '+': '₊', '-': '₋'
        }
        return subscript_map.get(char, char)

    def clear_history(self, instance=None):
        self.history_list.clear_widgets()

    def confirm_clear_history(self, instance):
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        layout.add_widget(Label(text="Are you sure you want to clear all history?"))

        button_row = BoxLayout(orientation='horizontal', spacing=10, size_hint_y=None, height=40)
        yes_btn = Button(text='Yes', background_color=(1, 0.3, 0.3, 1), color=(1, 1, 1, 1))
        no_btn = Button(text='Cancel', background_color=(0.6, 0.6, 0.6, 1), color=(1, 1, 1, 1))
        button_row.add_widget(yes_btn)
        button_row.add_widget(no_btn)

        layout.add_widget(button_row)
        popup = Popup(title="Clear History?", content=layout, size_hint=(0.8, 0.4))
        yes_btn.bind(
            on_press=lambda _: (self.auto_close_history_if_visible(), self.clear_history_animated(), popup.dismiss()))
        no_btn.bind(on_press=popup.dismiss)
        popup.open()

    def clear_history_animated(self):
        for widget in list(self.history_layout.children):
            fade = Animation(opacity=0, duration=0.3)
            fade.bind(on_complete=lambda *a, w=widget: self.history_layout.remove_widget(w))
            fade.start(widget)

        self.previous_results.clear()
        self.display.text = ''
        self.result_label.text = ''
        self.just_solved = False
        self.raw_result = None
        self.update_format_buttons_state()
        self.set_active_format_button(None)

    def auto_close_history_if_visible(self):
        if self.history_visible:
            self.toggle_history(self.history_button)

    def toggle_fraction_display(self, instance):
        if self.raw_result is None:
            return
        self.display_format = "normal"
        self.sig_fig_digits = 0
        self.dec_places_digits = 0
        self.sig_fig_button.text = "S.F"
        self.dec_place_button.text = "D.P"
        self.set_active_format_button(None)
        self.update_format_buttons_state()
        number = float(self.raw_result)

        if self.fraction_display_stage == 0:
            self.fraction_glow_color.rgba = (0, 1, 1, 0)
        elif self.fraction_display_stage == 1:
            self.fraction_glow_color.rgba = (1, 0.7, 0, 0)
        else:
            self.fraction_glow_color.rgba = (0.6, 0.3, 1, 0)

        glow_in = Animation(a=0.5, duration=0.05)
        glow_out = Animation(a=0, duration=0.3)
        (glow_in + glow_out).start(self.fraction_glow_color)

        try:
            number = float(self.raw_result)
            if self.fraction_display_stage == 0:
                frac = Fraction(number).limit_denominator()
                num = ''.join(self.get_superscript(d) for d in str(frac.numerator))
                den = ''.join(self.get_subscript(d) for d in str(frac.denominator))
                formatted = f"{num}⁄{den}"
                self.fraction_display_stage = 1

            elif self.fraction_display_stage == 1:
                frac = Fraction(number).limit_denominator()
                whole = frac.numerator // frac.denominator
                remainder = frac.numerator % frac.denominator

                if whole == 0 or remainder == 0:
                    formatted = self.format_number(number)
                    self.fraction_display_stage = 0
                else:
                    rem_sup = ''.join(self.get_superscript(str(remainder)))
                    rem_sub = ''.join(self.get_subscript(str(frac.denominator)))
                    formatted = f"{whole}{rem_sup}⁄{rem_sub}"
                    self.fraction_display_stage = 2

            else:
                formatted = self.format_number(number)
                self.fraction_display_stage = 0

            self.display.text = "= " + formatted
            self.result_label.text = f"Result: {formatted}"

        except Exception as e:
            self.result_label.text = "Error"
            self.fraction_display_stage = 0

    def ans_touch_down(self, instance, touch):
        if instance.collide_point(*touch.pos):
            self._ans_long_pressed = False
            self._ans_touch_time = Clock.schedule_once(self._trigger_ans_popup, 0.5)
            return True

    def insert_ans_value(self, instance):
        if hasattr(self, '_ans_popup'):
            self._ans_popup.dismiss()
        value = instance.text
        self.display.insert_text(value)
        self.expression += value

    def _trigger_ans_popup(self, dt):
        self._ans_long_pressed = True
        scroll_layout = BoxLayout(orientation='vertical', spacing=10, padding=10, size_hint_y=None)
        scroll_layout.bind(minimum_height=scroll_layout.setter('height'))
        if self.previous_results:
            for val in reversed(self.previous_results[-5:]):
                btn = Button(text=str(val), size_hint_y=None, height=40)
                btn.bind(on_press=self.insert_ans_value)
                scroll_layout.add_widget(btn)
        else:
            scroll_layout.add_widget(Label(text="No answer history yet.", size_hint_y=None, height=40))
        scroll = ScrollView(size_hint=(1, 1))
        scroll.add_widget(scroll_layout)
        content = BoxLayout(orientation='vertical', spacing=10, padding=10)
        content.add_widget(scroll)
        close_btn = Button(text="Close", size_hint_y=None, height=50)
        close_btn.bind(on_press=lambda *_: self._ans_popup.dismiss())
        content.add_widget(close_btn)
        self._ans_popup = Popup(title="Answer History", content=content, size_hint=(0.85, 0.6))
        self._ans_popup.open()

    def ans_touch_up(self, instance, touch):
        if hasattr(self, '_ans_touch_time') and self._ans_touch_time is not None:
            self._ans_touch_time.cancel()
        if not self._ans_long_pressed and instance.collide_point(*touch.pos):
            if self.raw_result is not None:
                value_str = str(self.raw_result)
                self.display.insert_text(value_str)
                self.expression = self.display.text
        self._ans_long_pressed = False
        return True

    def update_display_superscript_highlight(self):
        if self.superscript_mode:
            self.display.foreground_color = (1, 1, 0.6, 1)
            self.pulse_display_superscript(True)
        else:
            self.display.foreground_color = (1, 1, 1, 1)
            self.pulse_display_superscript(False)

    def pulse_display_superscript(self, enable):
        if hasattr(self, '_pulse_anim'):
            self._pulse_anim.cancel(self.display)
            self.display.canvas.opacity = 1

        if enable:
            self._pulse_anim = (
                    Animation(background_color=(0.2, 0.2, 0.4, 0.8), duration=0.5) +
                    Animation(background_color=(0.2, 0.2, 0.4, 0.3), duration=0.5)
            )
            self._pulse_anim.repeat = True
            self._pulse_anim.start(self.display)
        else:
            self.display.background_color = (0.1, 0.1, 0.1, 0.1)

    def to_dms(self, decimal_degrees):
        degrees = int(decimal_degrees)
        minutes_full = (decimal_degrees - degrees) * 60
        minutes = int(minutes_full)
        seconds = (minutes_full - minutes) * 60
        return f"{degrees}°{minutes}′{round(seconds, 2)}″"

    def on_memory_button_press(self, instance):
        label = instance.text
        try:
            if label == 'M+':
                if isinstance(self.last_result, (int, float)):
                    self.memory += float(self.last_result)
                    self.flash_message("Added to Memory")
                else:
                    self.flash_message("No result to store")

            elif label == 'M-':
                if isinstance(self.last_result, (int, float)):
                    self.memory -= float(self.last_result)
                    self.flash_message("Subtracted from Memory")
                else:
                    self.flash_message("No result to subtract")

            elif label == 'MR':
                self.display.text = str(self.memory)
                self.expression = str(self.memory)

            elif label == 'MC':
                self.memory = 0
                self.flash_message("Memory Cleared")
        except Exception as e:
            self.display.text = f"Error: {str(e)}"

    def flash_message(self, message, duration=1.5):
        self._flash_message = message
        self.display.text = message
        self.expression = ''
        Clock.schedule_once(lambda dt: self.clear_display_if_untouched(message), duration)

    def clear_display_if_untouched(self, message):
        if self.display.text == message:
            self.display.text = ''
            self.expression = ''
            self.display.cursor = (0, 0)
            self.just_solved = False
        self._flash_message = None

    def format_result(self, result):
        try:
            if result == int(result):
                return str(int(result))
            return str(round(result, 10)).rstrip('0').rstrip('.') if '.' in str(result) else str(result)
        except:
            return str(result)

    def update_memory_button_states(self, active=True):
        for btn in self.memory_buttons:
            if active:
                btn.disabled = False
                Animation(opacity=1, d=0.3).start(btn)
            else:
                btn.disabled = True
                Animation(opacity=0.3, d=0.3).start(btn)

    def toggle_inverse_mode(self, instance):
        if not self.inv_mode:
            self.sin_button.text = "sin⁻¹("
            self.cos_button.text = "cos⁻¹("
            self.tan_button.text = "tan⁻¹("
            self.inv_button.text = "INV⁻¹"
            self.inv_mode = True
            anim = Animation(a=0.6, duration=0.2)
            anim.start(self.inv_glow_color)
        else:
            self.sin_button.text = "sin("
            self.cos_button.text = "cos("
            self.tan_button.text = "tan("
            self.inv_button.text = "INV"
            self.inv_mode = False
            anim = Animation(a=0, duration=0.2)
            anim.start(self.inv_glow_color)

class ScientificCalculatorApp(App):
    def build(self):
        return CalculatorLayout()

if __name__ == '__main__':
    ScientificCalculatorApp().run()
