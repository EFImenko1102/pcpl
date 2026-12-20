import json
import os
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from quiz import Game

sessions = {}


def api(token, method, **params):
    url = f"https://api.telegram.org/bot{token}/{method}"
    data = json.dumps(params).encode()
    request = Request(url, data, {"Content-Type": "application/json"})
    with urlopen(request, timeout=40) as response:
        return json.load(response)["result"]


def handle(token, message):
    chat = message["chat"]["id"]
    user = (chat, message["from"]["id"])
    game = sessions.setdefault(user, Game())
    text, buttons = game.reply(message.get("text", "").strip())
    keyboard = [[{"text": label}] for label in buttons]
    api(token, "sendMessage", chat_id=chat, text=text,
        reply_markup={"keyboard": keyboard, "resize_keyboard": True})


def main():
    token = os.getenv("LAB6_BOT_TOKEN")
    if not token:
        raise SystemExit("Задайте LAB6_BOT_TOKEN или запустите demo.py.")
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

