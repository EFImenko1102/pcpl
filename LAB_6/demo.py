"""Локальная проверка диалога без токена и подключения к Telegram."""
import tkinter as tk

from quiz import Game

game = Game()


def show(choice):
    text, buttons = game.reply(choice)
    header.config(text=f"Python   /   {game.state.name}   ·   Локальная проверка")
    message.config(text=text)
    for widget in keyboard.winfo_children():
        widget.destroy()
    for label in buttons:
        tk.Button(keyboard, text=label, font=("Segoe UI", 12),
                  bg="#dcecf9", fg="#163653", relief="flat", pady=5,
                  command=lambda value=label: show(value)).pack(fill="x", pady=3)


root = tk.Tk()
root.title("Викторина по Python")
root.configure(bg="white")
root.geometry("470x435")
header = tk.Label(root, anchor="w",
         bg="#205680", fg="white", padx=20, pady=12,
         font=("Segoe UI", 13, "bold"))
header.pack(fill="x")
message = tk.Label(root, justify="left", anchor="w", height=5,
                   bg="white", fg="#143049", font=("Segoe UI", 14))
message.pack(fill="x", padx=20, pady=8)
keyboard = tk.Frame(root, bg="white")
keyboard.pack(fill="x", padx=20)
show("/start")
if __name__ == "__main__":
    root.mainloop()

