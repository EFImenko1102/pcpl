import unittest
from unittest.mock import patch

import main


class QuizTests(unittest.TestCase):
    def setUp(self):
        main.sessions.clear()

    def test_round(self):
        for choice in ("Начать", "8", "tuple", "6"):
            text, buttons = main.reply(1, choice)
        self.assertIn("2 из 3", text)
        self.assertIn("Ещё раз", buttons)
        self.assertNotIn(1, main.sessions)
        main.reply(1, "Ещё раз")
        self.assertEqual(main.sessions[1], (0, 0))

    def test_independent_players(self):
        main.reply(1, "Начать")
        main.reply(2, "Начать")
        main.reply(1, "8")
        self.assertEqual(main.sessions[2], (0, 0))
        main.reply(2, "В меню")
        self.assertEqual(main.sessions, {1: (1, 1)})

    def test_unknown_answer(self):
        main.reply(1, "Начать")
        text, buttons = main.reply(1, "10")
        self.assertIn("Вопрос 1", text)
        self.assertIn("8", buttons)

    @patch("main.api")
    def test_telegram_keyboard(self, api):
        message = {"chat": {"id": 5}, "from": {"id": 3}, "text": "/start"}
        main.handle("test", message)
        self.assertEqual(api.call_args.args, ("test", "sendMessage"))
        params = api.call_args.kwargs
        self.assertEqual(params["chat_id"], 5)
        self.assertEqual(params["reply_markup"]["keyboard"],
                         [[{"text": "Начать"}], [{"text": "Правила"}]])


if __name__ == "__main__":
    unittest.main()
