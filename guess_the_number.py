import tkinter as tk
from tkinter import messagebox
import random


root = tk.Tk()
root.title("Угадай число")
root.geometry("420x430")
root.resizable(False, False)
root.configure(bg="#171717")


BG = "#171717"
PANEL = "#222222"
BUTTON = "#8B5CF6"
BUTTON_ACTIVE = "#A78BFA"
TEXT = "#FFFFFF"


secret_number = random.randint(1, 100)
attempts = 0


def check_number():
    """Проверяет введённое число и сообщает, больше оно или меньше загаданного."""
    global attempts

    value = number_entry.get().strip()

    if not value.isdigit():
        messagebox.showwarning("Ошибка", "Введите целое число от 1 до 100.")
        return

    guess = int(value)

    if guess < 1 or guess > 100:
        messagebox.showwarning("Ошибка", "Число должно быть от 1 до 100.")
        return

    attempts += 1
    attempts_label.config(text=f"Попыток: {attempts}")

    if guess < secret_number:
        result_label.config(text="Загаданное число БОЛЬШЕ", fg="#F59E0B")
    elif guess > secret_number:
        result_label.config(text="Загаданное число МЕНЬШЕ", fg="#F59E0B")
    else:
        result_label.config(
            text=f"Правильно! Это число {secret_number}",
            fg="#22C55E"
        )
        check_button.config(state="disabled")
        messagebox.showinfo(
            "Победа!",
            f"Вы угадали число {secret_number} за {attempts} попыток!"
        )


def new_game():
    """Начинает новую игру, загадывает другое число и обнуляет попытки."""
    global secret_number, attempts

    secret_number = random.randint(1, 100)
    attempts = 0

    number_entry.delete(0, tk.END)
    attempts_label.config(text="Попыток: 0")
    result_label.config(text="Введите число от 1 до 100", fg=TEXT)
    check_button.config(state="normal")


title = tk.Label(
    root,
    text="УГАДАЙ ЧИСЛО",
    font=("Arial", 21, "bold"),
    bg=BG,
    fg=BUTTON
)
title.pack(pady=22)


description = tk.Label(
    root,
    text="Я загадал число от 1 до 100. Попробуй угадать!",
    font=("Arial", 11),
    bg=BG,
    fg=TEXT
)
description.pack(pady=8)


number_entry = tk.Entry(
    root,
    font=("Arial", 20),
    justify="center",
    bg=PANEL,
    fg=TEXT,
    insertbackground=TEXT,
    relief="flat"
)
number_entry.pack(padx=35, fill="x", ipady=10, pady=18)


check_button = tk.Button(
    root,
    text="Проверить число",
    font=("Arial", 13, "bold"),
    bg=BUTTON,
    fg=TEXT,
    activebackground=BUTTON_ACTIVE,
    relief="flat",
    command=check_number
)
check_button.pack(fill="x", padx=35, ipady=9)


result_label = tk.Label(
    root,
    text="Введите число от 1 до 100",
    font=("Arial", 12, "bold"),
    bg=BG,
    fg=TEXT
)
result_label.pack(pady=20)


attempts_label = tk.Label(
    root,
    text="Попыток: 0",
    font=("Arial", 12),
    bg=BG,
    fg=TEXT
)
attempts_label.pack(pady=5)


new_game_button = tk.Button(
    root,
    text="Новая игра",
    font=("Arial", 12, "bold"),
    bg=PANEL,
    fg=TEXT,
    activebackground=BUTTON_ACTIVE,
    relief="flat",
    command=new_game
)
new_game_button.pack(fill="x", padx=35, ipady=8, pady=18)


root.mainloop()
