from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.properties import NumericProperty, StringProperty
import random


class GuessGame(BoxLayout):
    secret_number = NumericProperty(0)
    attempts = NumericProperty(0)
    max_attempts = NumericProperty(10)
    start = NumericProperty(1)
    end = NumericProperty(100)
    wins = NumericProperty(0)
    losses = NumericProperty(0)
    result_text = StringProperty("")
    stats_text = StringProperty("Победы: 0 | Поражения: 0 | Процент побед: 0%")
    attempts_text = StringProperty("")

    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', **kwargs)

        # --- Интерфейс ---
        self.label_info = Label(text="Выберите диапазон и сложность")
        self.add_widget(self.label_info)

        self.entry_start = TextInput(text="1", multiline=False, input_filter='int')
        self.add_widget(self.entry_start)

        self.entry_end = TextInput(text="100", multiline=False, input_filter='int')
        self.add_widget(self.entry_end)

        self.button_easy = Button(text="Лёгкий (15)")
        self.button_easy.bind(on_press=lambda x: self.set_difficulty(15))
        self.add_widget(self.button_easy)

        self.button_medium = Button(text="Средний (10)")
        self.button_medium.bind(on_press=lambda x: self.set_difficulty(10))
        self.add_widget(self.button_medium)

        self.button_hard = Button(text="Сложный (5)")
        self.button_hard.bind(on_press=lambda x: self.set_difficulty(5))
        self.add_widget(self.button_hard)

        self.button_start = Button(text="Начать игру", background_color=(0, 1, 0, 1))
        self.button_start.bind(on_press=lambda x: self.start_game())
        self.add_widget(self.button_start)

        self.entry_guess = TextInput(text="", multiline=False, input_filter='int')
        self.add_widget(self.entry_guess)

        self.button_guess = Button(text="Проверить")
        self.button_guess.bind(on_press=lambda x: self.check_guess())
        self.add_widget(self.button_guess)

        self.button_new_game = Button(text="Новая игра")
        self.button_new_game.bind(on_press=lambda x: self.start_game())
        self.add_widget(self.button_new_game)

        self.label_result = Label(text="", color=(0, 0, 0, 1))
        self.add_widget(self.label_result)

        self.label_stats = Label(text=self.stats_text)
        self.add_widget(self.label_stats)

        self.label_attempts = Label(text="")
        self.add_widget(self.label_attempts)

        # начальный фон серый
        self.background_color = (0.8, 0.8, 0.8, 1)
        self.update_background()

    def set_difficulty(self, attempts):
        self.max_attempts = attempts

    def start_game(self):
        try:
            self.start = int(self.entry_start.text)
            self.end = int(self.entry_end.text)
        except ValueError:
            self.start = 1
            self.end = 100
        if self.start >= self.end:
            self.start, self.end = 1, 100

        self.secret_number = random.randint(self.start, self.end)
        self.attempts = 0
        self.result_text = f"Новая игра! Число от {self.start} до {self.end}"
        self.label_result.text = self.result_text
        self.update_attempts()
        self.update_background()

    def check_guess(self):
        try:
            guess = int(self.entry_guess.text)
        except ValueError:
            self.result_text = "Введите число!"
            self.label_result.text = self.result_text
            self.entry_guess.text = ""
            return

        if guess < self.start or guess > self.end:
            self.result_text = f"Введите число от {self.start} до {self.end}"
            self.label_result.text = self.result_text
            self.entry_guess.text = ""
            return

        self.attempts += 1
        self.update_attempts()

        if guess > self.secret_number:
            self.result_text = "Слишком много"
            self.label_result.color = (1, 0, 0, 1)  # красный
        elif guess < self.secret_number:
            self.result_text = "Слишком мало"
            self.label_result.color = (1, 0, 0, 1)
        else:
            self.result_text = "Вы угадали!"
            self.label_result.color = (0, 1, 0, 1)  # зеленый
            self.wins += 1

        if self.attempts >= self.max_attempts and guess != self.secret_number:
            self.result_text = f"Проигрыш! Число было {self.secret_number}"
            self.label_result.color = (1, 0, 0, 1)
            self.losses += 1

        self.label_result.text = self.result_text
        self.entry_guess.text = ""
        self.update_stats()
        self.update_background()

    def update_stats(self):
        total = self.wins + self.losses
        win_rate = (self.wins / total) * 100 if total > 0 else 0
        self.label_stats.text = f"Победы: {self.wins} | Поражения: {self.losses} | Процент побед: {win_rate:.1f}%"

    def update_attempts(self):
        remaining = self.max_attempts - self.attempts
        self.label_attempts.text = f"Осталось попыток: {remaining}"

    def update_background(self):
        """Меняем фон по прогрессу"""
        ratio = self.attempts / self.max_attempts if self.max_attempts else 0
        if self.attempts == 0:
            self.background_color = (0, 1, 0, 1)  # зелёный после старта
        elif ratio < 1 / 3:
            self.background_color = (0, 1, 0, 1)  # зелёный
        elif ratio < 2 / 3:
            self.background_color = (1, 1, 0, 1)  # жёлтый
        else:
            self.background_color = (1, 0, 0, 1)  # красный
        self.canvas.before.clear()
        with self.canvas.before:
            from kivy.graphics import Color, Rectangle
            Color(*self.background_color)
            Rectangle(pos=self.pos, size=self.size)


class GuessGameApp(App):
    def build(self):
        return GuessGame()


if __name__ == "__main__":
    GuessGameApp().run()