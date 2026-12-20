# Лабораторная работа №5. Викторина по Python

[Задание](https://github.com/ugapanyuk/BKIT_2021/wiki/lab_bot1)

Команды PowerShell выполняются из корня проекта. Сторонние пакеты не нужны.

## Проверка без Telegram

```powershell
.\.venv\Scripts\python.exe LAB_5/demo.py
.\.venv\Scripts\python.exe -m unittest discover -s LAB_5 -v
```

Окно Tkinter использует ту же функцию reply, что и бот. В тесте клавиатуры сетевой вызов заменён имитацией.

## Запуск в Telegram

Создайте бота в [BotFather](https://t.me/BotFather) командой /newbot. Запуск через PowerShell 7.

```powershell
$env:BOT_TOKEN = Read-Host "Токен Telegram" -MaskInput
try { .\.venv\Scripts\python.exe LAB_5/main.py } finally { Remove-Item Env:BOT_TOKEN }
```

Откройте чат с ботом и отправьте /start. Нажмите «Начать», затем «8», «tuple», «6». Бот покажет 2 из 3 и предложит повторить игру. Команда /help выводит правила. Кнопка «В меню» сбрасывает результат. Для остановки нажмите Ctrl+C.

Пока программа работает, она получает сообщения через getUpdates. Прогресс хранится в памяти отдельно для каждого игрока в каждом чате и сбрасывается при перезапуске.


