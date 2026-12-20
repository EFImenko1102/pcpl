import unittest
from unittest.mock import patch

import main
from quiz import Game, State


class TestGame(unittest.TestCase):
    def setUp(self):
        self.game = Game()

    def play(self, *actions):
        for action in actions:
            text, buttons = self.game.reply(action)
        return text, buttons

    def test_states(self):
        self.assertEqual(len(State), 3)
        for action, expected in [
            ("/start", State.MENU), ("Правила", State.MENU),
            ("Начать", State.QUIZ), ("8", State.QUIZ),
            ("list", State.QUIZ), ("6", State.RESULT),
            ("Разбор ответов", State.RESULT), ("В меню", State.MENU)
        ]:
            with self.subTest(action=action):
                self.game.reply(action)
                self.assertEqual(self.game.state, expected)

    def test_score_and_review(self):
        text, buttons = self.play("Начать", "8", "tuple", "6")
        self.assertIn("2 из 3", text)
        self.assertIn("Разбор ответов", buttons)
        self.assertIn("tuple · верно — list", self.play("Разбор ответов")[0])

    def test_retry(self):
        self.assertIn("3 из 3", self.play("Начать", "8", "list", "6")[0])
        self.play("Ещё раз")
        self.assertEqual(self.game.state, State.QUIZ)
        self.assertEqual(self.game.answers, [])

    def test_cancel(self):
        self.play("Начать", "8", "В меню")
        self.assertEqual(self.game, Game())

    def test_invalid_input(self):
        self.play("Ещё раз", "8")
        self.assertEqual(self.game, Game())
        self.play("Начать", "8", "8", "/help", "Ещё раз")
        self.assertEqual(self.game.answers, ["8"])
        self.assertIn("QUIZ", self.play("/state")[0])

    @patch("main.api")
    def test_sessions(self, api):
        main.sessions.clear()
        for chat, user, text in [(1, 1, "Начать"), (1, 2, "8"), (2, 1, "8")]:
            main.handle("test", {"chat": {"id": chat}, "from": {"id": user},
                                 "text": text})
        self.assertEqual(main.sessions[1, 1].state, State.QUIZ)
        self.assertEqual(main.sessions[1, 2].state, State.MENU)
        self.assertEqual(main.sessions[2, 1].state, State.MENU)
        keyboard = api.call_args.kwargs["reply_markup"]["keyboard"]
        self.assertEqual(keyboard[0], [{"text": "Начать"}])


if __name__ == "__main__":
    unittest.main()
