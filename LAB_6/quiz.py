from dataclasses import dataclass, field
from enum import Enum, auto


class State(Enum):
    MENU = auto()
    QUIZ = auto()
    RESULT = auto()


QUESTIONS = [
    ("Чему равно 2 ** 3?", ["6", "8", "9"], "8"),
    ("Какой тип данных изменяемый?", ["tuple", "str", "list"], "list"),
    ("Что вернёт len('Python')?", ["5", "6", "7"], "6"),
]


@dataclass
class Game:
    state: State = State.MENU
    answers: list[str] = field(default_factory=list)

    def screen(self):
        if self.state == State.MENU:
            return "Викторина по Python\nТри вопроса. Готовы?", ["Начать", "Правила"]

        if self.state == State.QUIZ:
            index = len(self.answers)
            question, choices, _ = QUESTIONS[index]
            title = f"Вопрос {index + 1} из {len(QUESTIONS)}"
            return title + "\n" + question, choices + ["В меню"]

        score = sum(a == q[2] for a, q in zip(self.answers, QUESTIONS))
        result = f"Ваш результат — {score} из {len(QUESTIONS)}."
        return result, ["Разбор ответов", "Ещё раз", "В меню"]

    def review(self):
        lines = []
        for i, (answer, question) in enumerate(zip(self.answers, QUESTIONS), 1):
            correct = question[2]
            note = "верно" if answer == correct else f"верно — {correct}"
            lines.append(f"{i}. Ваш ответ {answer} · {note}")
        return "\n".join(lines)

    def reply(self, text):
        note = ""
        if text in ("/start", "В меню"):
            self.answers.clear()
            self.state = State.MENU
        elif text == "/state":
            note = f"Текущее состояние — {self.state.name}"
        elif text == "/help" or (self.state == State.MENU and text == "Правила"):
            note = "Верный ответ даёт один балл.\n«В меню» сбрасывает игру."
        elif self.state == State.MENU and text == "Начать":
            self.state = State.QUIZ
        elif self.state == State.QUIZ:
            _, choices, correct = QUESTIONS[len(self.answers)]
            if text in choices:
                self.answers.append(text)
                note = "Верно!" if text == correct else f"Верный ответ — {correct}."
                if len(self.answers) == len(QUESTIONS):
                    self.state = State.RESULT
            else:
                note = "Выберите один из вариантов."
        elif self.state == State.RESULT and text == "Ещё раз":
            self.answers.clear()
            self.state = State.QUIZ
        elif self.state == State.RESULT and text == "Разбор ответов":
            note = self.review()
        else:
            note = "Выберите действие на клавиатуре."

        prompt, buttons = self.screen()
        return (note + "\n" + prompt if note else prompt), buttons
