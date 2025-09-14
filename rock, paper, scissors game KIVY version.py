import os
os.environ["KIVY_GL_BACKEND"] = "angle_sdl2"

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.clock import Clock
from random import choice

class RPSGame(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.padding = 20
        self.spacing = 10

        # Game state
        self.player_score = 0
        self.computer_score = 0
        self.limits = 5
        self.games_played = 1

        # Countdown state
        self.pending_player_choice = None
        self.countdown_value = 3

        # Display labels
        self.status = Label(text="Welcome to Rock Paper Scissors!", font_size=20)
        self.add_widget(self.status)

        self.score_label = Label(text="Score: You 0 - 0 Computer", font_size=18)
        self.add_widget(self.score_label)

        self.choice_label = Label(text="", font_size=16)
        self.add_widget(self.choice_label)

        # Button Grid
        self.button_grid = GridLayout(cols=3, spacing=10, size_hint=(1, None), height=60)

        for choice_ in ["Rock", "Paper", "Scissors"]:
            btn = Button(text=choice_, font_size=16)
            btn.bind(on_press=self.play_turn)
            self.button_grid.add_widget(btn)

        self.add_widget(self.button_grid)

        # Quit Button
        quit_btn = Button(text="Quit", font_size=16, size_hint=(1, None), height=50, background_color=(1, 0, 0, 1))
        quit_btn.bind(on_press=self.quit_game)
        self.add_widget(quit_btn)

    def play_turn(self, instance):
        self.pending_player_choice = instance.text.lower()
        self.countdown_value = 1
        self.choice_label.text = f"Revealing result in {self.countdown_value}..."
        self.disable_choice_buttons()
        self.countdown_event = Clock.schedule_interval(self.countdown_tick, 1)

    def countdown_tick(self, dt):
        self.countdown_value -= 1
        if self.countdown_value > 0:
            self.choice_label.text = f"Revealing result in {self.countdown_value}..."
        else:
            self.countdown_event.cancel()
            self.reveal_result()

    def reveal_result(self):
        player = self.pending_player_choice
        comp = choice(["rock", "paper", "scissors"])

        if player == comp:
            result = "It's a draw!"
        elif (player == "rock" and comp == "scissors") or \
             (player == "paper" and comp == "rock") or \
             (player == "scissors" and comp == "paper"):
            self.player_score += 1
            result = "You won!"
        else:
            self.computer_score += 1
            result = "You lost!"

        self.choice_label.text = f"You chose {player.capitalize()} | Computer chose {comp.capitalize()}\n{result}"
        self.score_label.text = f"Score: You {self.player_score} - {self.computer_score} Computer"
        self.enable_choice_buttons()

        if self.player_score == self.limits or self.computer_score == self.limits:
            Clock.schedule_once(self.end_game, 1.5)

    def end_game(self, dt):
        if self.player_score == self.limits:
            final_message = f"🎉 Congratulations! You won {self.player_score} : {self.computer_score}"
        else:
            final_message = f"😢 You lost {self.player_score} : {self.computer_score}"

        self.clear_widgets()
        self.add_widget(Label(text=final_message, font_size=20))
        self.add_widget(Label(text="Would you like to play again?", font_size=16))

        button_grid = GridLayout(cols=2, spacing=10, size_hint=(1, None), height=60)

        yes_btn = Button(text="Yes", font_size=16)
        yes_btn.bind(on_press=self.reset_game)
        button_grid.add_widget(yes_btn)

        no_btn = Button(text="No", font_size=16)
        no_btn.bind(on_press=self.quit_game)
        button_grid.add_widget(no_btn)

        self.add_widget(button_grid)

    def reset_game(self, instance):
        self.clear_widgets()
        self.__init__()  # restart everything

    def quit_game(self, instance):
        App.get_running_app().stop()

    def disable_choice_buttons(self):
        for btn in self.button_grid.children:
            btn.disabled = True

    def enable_choice_buttons(self):
        for btn in self.button_grid.children:
            btn.disabled = False

class RPSApp(App):
    def build(self):
        return RPSGame()

if __name__ == "__main__":
    RPSApp().run()