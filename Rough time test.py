import os
os.environ["KIVY_GL_BACKEND"] = "angle_sdl2"

from kivy.app import App
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.widget import Widget
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.progressbar import ProgressBar
from kivy.uix.popup import Popup

class Timer(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.padding = 40
        self.spacing = 20

        # Initial time: 1 minute, 5 seconds, 0 mini seconds
        self.total_time = 60.00  # seconds as float (65.00 = 1m 5s)

        self.original_time = self.total_time
        self.timer_running = False
        self.event = None

        self.label = Label(text=self.format_time(self.total_time), font_size=60)
        self.add_widget(self.label)

        self.progress_bar = ProgressBar(max=self.total_time, value=0, size_hint_y=0.05)
        self.add_widget(self.progress_bar)

        # Buttons
        btn_layout = BoxLayout(size_hint=(1, 0.3), spacing=10)

        self.start_btn = Button(text="▶ Start", on_press=self.start_timer)
        self.pause_btn = Button(text="⏸ Pause", on_press=self.pause_resume_timer)
        self.restart_btn = Button(text="🔄 Restart", on_press=self.restart_timer)

        btn_layout.add_widget(self.start_btn)
        btn_layout.add_widget(self.pause_btn)
        btn_layout.add_widget(self.restart_btn)

        self.add_widget(btn_layout)

    def format_time(self, total_seconds):
        hrs = int(total_seconds) // 3600
        mins = (int(total_seconds) % 3600) // 60
        secs = int(total_seconds) % 60
        millis = int((total_seconds - int(total_seconds)) * 100)
        return f"{hrs:02d}:{mins:02d}:{secs:02d}.{millis:02d}"

    def start_timer(self, instance):
        if not self.timer_running:
            self.event = Clock.schedule_interval(self.update_timer, 0.01)
            self.timer_running = True

    def update_timer(self, dt):
        if self.total_time > 0:
            self.total_time -= dt
            if self.total_time < 0:
                self.total_time = 0
            self.label.text = self.format_time(self.total_time)
            self.progress_bar.value = self.original_time - self.total_time
        else:
            self.label.text = "⏰ Time's up!"
            self.progress_bar.value = self.original_time
            if self.event:
                self.event.cancel()
            self.timer_running = False

    def pause_resume_timer(self, instance):
        if self.timer_running:
            self.event.cancel()
            self.timer_running = False
            self.pause_btn.text = "▶ Resume"
        else:
            self.event = Clock.schedule_interval(self.update_timer, 0.01)
            self.timer_running = True
            self.pause_btn.text = "⏸ Pause"

    def restart_timer(self, instance):
        if self.event:
            self.event.cancel()
        self.total_time = self.original_time
        self.label.text = self.format_time(self.total_time)
        self.progress_bar.value = 0
        self.timer_running = False
        self.pause_btn.text = "⏸ Pause"


class TimerApp(App):
    def build(self):
        return Timer()


if __name__ == "__main__":
    TimerApp().run()
