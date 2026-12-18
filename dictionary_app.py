import tkinter as tk
from tkinter import messagebox
import json


root = tk.Tk()
root.title("Словарь")
root.geometry("520x560")
root.resizable(False, False)
root.configure(bg="#171717")


BG = "#171717"
PANEL = "#222222"
BUTTON = "#8B5CF6"
BUTTON_ACTIVE = "#A78BFA"
TEXT = "#FFFFFF"
DATA_FILE = "dictionary.json"


dictionary = {
    "hello": "привет",
    "goodbye": "до свидания",
    "friend": "друг",
    "school": "школа",
    "book": "книга",
    "computer": "компьютер",
    "apple": "яблоко",
    "water": "вода",
    "family": "семья",
    "love": "любовь"
}


def save_dictionary():
    """Сохраняет словарь в JSON-файл."""
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(dictionary, file, ensure_ascii=False, indent=4)
    except OSError:
        messagebox.showerror("Ошибка", "Не удалось сохранить словарь.")


def load_dictionary():
    """Загружает сохранённые слова из файла, если он существует."""
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            saved_words = json.load(file)

        if isinstance(saved_words, dict):
            dictionary.update(saved_words)

    except FileNotFoundError:
        pass
    except (OSError, json.JSONDecodeError):
        messagebox.showwarning(
            "Предупреждение",
            "Не удалось прочитать файл словаря. Будет открыт начальный словарь."
        )


def update_list(words=None):
    """Показывает слова и переводы в списке приложения."""
    word_list.delete(0, tk.END)

    if words is None:
        words = dictionary

    for word in sorted(words):
        word_list.insert(tk.END, f"{word} — {words[word]}")


def search_word():
    """Ищет слово или перевод по введённому запросу."""
    query = search_entry.get().strip().lower()

    if not query:
        update_list()
        return

    found = {
        word: translation
        for word, translation in dictionary.items()
        if query in word.lower() or query in translation.lower()
    }

    update_list(found)

    if not found:
        messagebox.showinfo("Поиск", "Совпадений не найдено.")


def add_word():
    """Добавляет новое слово и его перевод в словарь."""
    word = word_entry.get().strip().lower()
    translation = translation_entry.get().strip()

    if not word or not translation:
        messagebox.showwarning(
            "Предупреждение",
            "Заполните оба поля: слово и перевод."
        )
        return

    dictionary[word] = translation
    word_entry.delete(0, tk.END)
    translation_entry.delete(0, tk.END)

    save_dictionary()
    update_list()


def delete_word():
    """Удаляет выбранное слово из словаря."""
    selected = word_list.curselection()

    if not selected:
        messagebox.showwarning("Предупреждение", "Сначала выберите слово.")
        return

    selected_text = word_list.get(selected[0])
    word = selected_text.split(" — ", 1)[0]

    if word in dictionary:
        del dictionary[word]
        save_dictionary()
        update_list()


def clear_search():
    """Очищает поле поиска и снова показывает весь словарь."""
    search_entry.delete(0, tk.END)
    update_list()


load_dictionary()


title = tk.Label(
    root,
    text="МОЙ СЛОВАРЬ",
    font=("Arial", 21, "bold"),
    bg=BG,
    fg=BUTTON
)
title.pack(pady=15)


search_frame = tk.Frame(root, bg=BG)
search_frame.pack(fill="x", padx=20)


search_entry = tk.Entry(
    search_frame,
    font=("Arial", 12),
    bg=PANEL,
    fg=TEXT,
    insertbackground=TEXT,
    relief="flat"
)
search_entry.pack(side="left", fill="x", expand=True, ipady=9)


search_button = tk.Button(
    search_frame,
    text="Найти",
    font=("Arial", 10, "bold"),
    bg=BUTTON,
    fg=TEXT,
    activebackground=BUTTON_ACTIVE,
    relief="flat",
    command=search_word
)
search_button.pack(side="left", padx=6, ipady=5)


reset_button = tk.Button(
    search_frame,
    text="Все",
    font=("Arial", 10, "bold"),
    bg=PANEL,
    fg=TEXT,
    activebackground=BUTTON_ACTIVE,
    relief="flat",
    command=clear_search
)
reset_button.pack(side="left", ipady=5)


list_label = tk.Label(
    root,
    text="Слова и переводы",
    font=("Arial", 13, "bold"),
    bg=BG,
    fg=TEXT
)
list_label.pack(pady=10)


word_list = tk.Listbox(
    root,
    font=("Arial", 12),
    bg=PANEL,
    fg=TEXT,
    selectbackground=BUTTON,
    selectforeground=TEXT,
    relief="flat",
    height=12
)
word_list.pack(fill="both", expand=True, padx=20, pady=5)


delete_button = tk.Button(
    root,
    text="Удалить выбранное слово",
    font=("Arial", 11, "bold"),
    bg=PANEL,
    fg=TEXT,
    activebackground=BUTTON_ACTIVE,
    relief="flat",
    command=delete_word
)
delete_button.pack(fill="x", padx=20, pady=8, ipady=6)


add_label = tk.Label(
    root,
    text="Добавить новое слово",
    font=("Arial", 13, "bold"),
    bg=BG,
    fg=TEXT
)
add_label.pack(pady=5)


word_entry = tk.Entry(
    root,
    font=("Arial", 11),
    bg=PANEL,
    fg=TEXT,
    insertbackground=TEXT,
    relief="flat"
)
word_entry.pack(fill="x", padx=20, ipady=7, pady=4)
word_entry.insert(0, "Слово на английском")


translation_entry = tk.Entry(
    root,
    font=("Arial", 11),
    bg=PANEL,
    fg=TEXT,
    insertbackground=TEXT,
    relief="flat"
)
translation_entry.pack(fill="x", padx=20, ipady=7, pady=4)
translation_entry.insert(0, "Перевод на русском")


add_button = tk.Button(
    root,
    text="Добавить слово",
    font=("Arial", 11, "bold"),
    bg=BUTTON,
    fg=TEXT,
    activebackground=BUTTON_ACTIVE,
    relief="flat",
    command=add_word
)
add_button.pack(fill="x", padx=20, pady=(5, 15), ipady=7)


update_list()

root.mainloop()
