import json
import os
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


QUESTIONS = [
    ("Чему равно 2 ** 3?", ["6", "8", "9"], "8"),
    ("Какой тип данных изменяемый?", ["tuple", "str", "list"], "list"),
    ("Что вернёт len('Python')?", ["5", "6", "7"], "6"),
]
MENU = ["Начать", "Правила"]
sessions = {}


def reply(user, text):
    if text in ("/start", "В меню"):
        sessions.pop(user, None)
        return "Викторина по Python\nПроверим знания за три вопроса?", MENU
    if text in ("/help", "Правила"):
        return ("За верный ответ начисляется один балл.\n"
                "Кнопка «В меню» завершает игру.", ["Начать", "В меню"])

    feedback = ""
    if text in ("Начать", "Ещё раз"):
        index, score = 0, 0
    elif user in sessions:
        index, score = sessions[user]
        _, choices, correct = QUESTIONS[index]
        if text not in choices:
            feedback = "Выберите ответ на клавиатуре.\n"
        else:
            if text == correct:
                feedback = "Верно!\n"
                score += 1
            else:
                feedback = f"Правильный ответ — {correct}.\n"
            index += 1
    else:
        return "Нажмите «Начать», чтобы открыть викторину.", MENU

    if index == len(QUESTIONS):
        del sessions[user]
        result = f"Ваш результат — {score} из {index}."
        return feedback + result, ["Ещё раз", "В меню"]

    sessions[user] = index, score
    question, choices, _ = QUESTIONS[index]
    title = f"Вопрос {index + 1} из {len(QUESTIONS)}"
    return feedback + title + "\n" + question, choices + ["В меню"]


def api(token, method, **params):
    url = f"https://api.telegram.org/bot{token}/{method}"
    data = json.dumps(params).encode()
    request = Request(url, data, {"Content-Type": "application/json"})
    with urlopen(request, timeout=40) as response:
        return json.load(response)["result"]


def handle(token, message):
    chat = message["chat"]["id"]
    user = (chat, message["from"]["id"])
    text, buttons = reply(user, message.get("text", "").strip())
    keyboard = [[{"text": label}] for label in buttons]
    api(token, "sendMessage", chat_id=chat, text=text,
        reply_markup={"keyboard": keyboard, "resize_keyboard": True})


def main():
    token = os.getenv("BOT_TOKEN")
    if not token:
        raise SystemExit("Задайте BOT_TOKEN или запустите demo.py.")
    offset = 0
    connected = False
    while True:
        try:
            updates = api(token, "getUpdates", offset=offset,
                          timeout=25 if connected else 1, allowed_updates=["message"])
            if not connected:
                print("Telegram подключён. Бот принимает сообщения.", flush=True)
                connected = True
            for update in updates:
                offset = update["update_id"] + 1
                message = update.get("message", {})
                if "from" in message:
                    handle(token, message)
        except HTTPError as error:
            if error.code in (401, 404, 409):
                raise SystemExit(f"Проверьте токен и запуск бота ({error.code}).") from None
            print("Ошибка Telegram", error.code)
            time.sleep(5)
        except (URLError, TimeoutError, ConnectionError):
            print("Нет связи с Telegram. Повтор через 5 секунд.")
            time.sleep(5)


if __name__ == "__main__":
    main()
