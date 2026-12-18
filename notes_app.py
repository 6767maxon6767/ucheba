import tkinter as tk
from tkinter import messagebox


root = tk.Tk()
root.title("Заметки")
root.geometry("500x550")
root.resizable(False, False)
root.configure(bg="#171717")


BG = "#171717"
PANEL = "#222222"
BUTTON = "#8B5CF6"
BUTTON_ACTIVE = "#A78BFA"
TEXT = "#FFFFFF"


notes = []


def update_list():
    """Обновляет список заметок в главном окне."""
    note_list.delete(0, tk.END)

    for note in notes:
        note_list.insert(tk.END, note)


def add_note():
    """Добавляет новую заметку из поля ввода."""
    text = note_entry.get().strip()

    if not text:
        messagebox.showwarning("Предупреждение", "Введите текст заметки.")
        return

    notes.append(text)
    note_entry.delete(0, tk.END)
    update_list()


def delete_note():
    """Удаляет выбранную заметку из списка."""
    selected = note_list.curselection()

    if not selected:
        messagebox.showwarning("Предупреждение", "Сначала выберите заметку.")
        return

    notes.pop(selected[0])
    update_list()


def clear_all():
    """Удаляет все заметки после подтверждения пользователя."""
    if not notes:
        messagebox.showinfo("Информация", "Список заметок уже пуст.")
        return

    answer = messagebox.askyesno(
        "Подтверждение",
        "Вы действительно хотите удалить все заметки?"
    )

    if answer:
        notes.clear()
        update_list()


def save_notes():
    """Сохраняет все заметки в текстовый файл."""
    try:
        with open("notes.txt", "w", encoding="utf-8") as file:
            for note in notes:
                file.write(note + "\n")

        messagebox.showinfo("Сохранение", "Заметки успешно сохранены в notes.txt.")

    except OSError:
        messagebox.showerror("Ошибка", "Не удалось сохранить заметки.")


def load_notes():
    """Загружает заметки из текстового файла при запуске программы."""
    try:
        with open("notes.txt", "r", encoding="utf-8") as file:
            notes.extend(line.rstrip("\n") for line in file if line.rstrip("\n"))

        update_list()

    except FileNotFoundError:
        pass
    except OSError:
        messagebox.showerror("Ошибка", "Не удалось загрузить заметки.")


title = tk.Label(
    root,
    text="МОИ ЗАМЕТКИ",
    font=("Arial", 20, "bold"),
    bg=BG,
    fg=BUTTON
)
title.pack(pady=18)


note_entry = tk.Entry(
    root,
    font=("Arial", 13),
    bg=PANEL,
    fg=TEXT,
    insertbackground=TEXT,
    relief="flat"
)
note_entry.pack(fill="x", padx=20, ipady=12)


add_button = tk.Button(
    root,
    text="Добавить заметку",
    font=("Arial", 12, "bold"),
    bg=BUTTON,
    fg=TEXT,
    activebackground=BUTTON_ACTIVE,
    relief="flat",
    command=add_note
)
add_button.pack(fill="x", padx=20, pady=10, ipady=7)


list_label = tk.Label(
    root,
    text="Список заметок",
    font=("Arial", 13, "bold"),
    bg=BG,
    fg=TEXT
)
list_label.pack(pady=8)


note_list = tk.Listbox(
    root,
    font=("Arial", 12),
    bg=PANEL,
    fg=TEXT,
    selectbackground=BUTTON,
    selectforeground=TEXT,
    relief="flat",
    height=12
)
note_list.pack(fill="both", expand=True, padx=20, pady=5)


delete_button = tk.Button(
    root,
    text="Удалить выбранную",
    font=("Arial", 11, "bold"),
    bg=BUTTON,
    fg=TEXT,
    activebackground=BUTTON_ACTIVE,
    relief="flat",
    command=delete_note
)
delete_button.pack(fill="x", padx=20, pady=5, ipady=6)


save_button = tk.Button(
    root,
    text="Сохранить заметки",
    font=("Arial", 11, "bold"),
    bg=BUTTON,
    fg=TEXT,
    activebackground=BUTTON_ACTIVE,
    relief="flat",
    command=save_notes
)
save_button.pack(fill="x", padx=20, pady=5, ipady=6)


clear_button = tk.Button(
    root,
    text="Очистить все",
    font=("Arial", 11, "bold"),
    bg=PANEL,
    fg=TEXT,
    activebackground=BUTTON_ACTIVE,
    relief="flat",
    command=clear_all
)
clear_button.pack(fill="x", padx=20, pady=(5, 15), ipady=6)


load_notes()

root.mainloop()
