import tkinter as tk
from tkinter import ttk, messagebox

try:
    from deep_translator import GoogleTranslator
except ImportError:
    GoogleTranslator = None


LANGUAGES = {
    "Автоопределение": "auto",
    "Английский": "en",
    "Русский": "ru",
    "Немецкий": "de",
    "Французский": "fr",
    "Испанский": "es",
    "Итальянский": "it",
    "Португальский": "pt",
    "Нидерландский": "nl",
    "Польский": "pl",
    "Украинский": "uk",
    "Турецкий": "tr",
    "Китайский": "zh-CN",
    "Японский": "ja",
    "Корейский": "ko",
    "Арабский": "ar",
}


class TranslatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Переводчик")
        self.root.geometry("850x600")
        self.root.minsize(650, 480)

        self.source_lang = tk.StringVar(value="Автоопределение")
        self.target_lang = tk.StringVar(value="Английский")
        self.status = tk.StringVar(value="Готов к переводу")

        self.build_ui()

    def build_ui(self):
        main = ttk.Frame(self.root, padding=16)
        main.pack(fill="both", expand=True)

        ttk.Label(main, text="ПЕРЕВОДЧИК", font=("Arial", 20, "bold")).pack(pady=(0, 14))

        language_bar = ttk.Frame(main)
        language_bar.pack(fill="x", pady=(0, 10))

        names = list(LANGUAGES.keys())
        self.source_box = ttk.Combobox(
            language_bar, textvariable=self.source_lang, values=names,
            state="readonly", width=23
        )
        self.source_box.pack(side="left", fill="x", expand=True)

        ttk.Button(language_bar, text="⇄", width=4, command=self.swap_languages).pack(side="left", padx=8)

        self.target_box = ttk.Combobox(
            language_bar, textvariable=self.target_lang,
            values=[name for name in names if name != "Автоопределение"],
            state="readonly", width=23
        )
        self.target_box.pack(side="left", fill="x", expand=True)

        panels = ttk.Frame(main)
        panels.pack(fill="both", expand=True)

        left = ttk.Frame(panels)
        left.pack(side="left", fill="both", expand=True, padx=(0, 6))
        right = ttk.Frame(panels)
        right.pack(side="left", fill="both", expand=True, padx=(6, 0))

        ttk.Label(left, text="Исходный текст").pack(anchor="w", pady=(0, 5))
        self.input_text = tk.Text(left, wrap="word", font=("Arial", 12), height=12)
        self.input_text.pack(fill="both", expand=True)

        ttk.Label(right, text="Перевод").pack(anchor="w", pady=(0, 5))
        self.output_text = tk.Text(
            right, wrap="word", font=("Arial", 12), height=12,
            state="disabled", background="#f3f5f7"
        )
        self.output_text.pack(fill="both", expand=True)

        buttons = ttk.Frame(main)
        buttons.pack(fill="x", pady=12)

        ttk.Button(buttons, text="Перевести", command=self.translate).pack(side="left", fill="x", expand=True)
        ttk.Button(buttons, text="Копировать перевод", command=self.copy_translation).pack(side="left", padx=6)
        ttk.Button(buttons, text="Очистить", command=self.clear).pack(side="left")

        ttk.Label(main, textvariable=self.status, foreground="#526579").pack(anchor="w")

        ttk.Label(
            main,
            text="Для перевода нужен интернет. Используется библиотека deep-translator.",
            foreground="#777777"
        ).pack(anchor="w", pady=(8, 0))

    def set_output(self, text):
        self.output_text.config(state="normal")
        self.output_text.delete("1.0", "end")
        self.output_text.insert("1.0", text)
        self.output_text.config(state="disabled")

    def translate(self):
        text = self.input_text.get("1.0", "end").strip()
        if not text:
            messagebox.showwarning("Нет текста", "Сначала введи текст для перевода.")
            return

        if GoogleTranslator is None:
            messagebox.showerror(
                "Не установлена библиотека",
                "Установи библиотеку командой:\n\npip install deep-translator"
            )
            return

        source = LANGUAGES[self.source_lang.get()]
        target = LANGUAGES[self.target_lang.get()]

        if source == target:
            messagebox.showinfo("Языки совпадают", "Выбери разные языки.")
            return

        self.status.set("Перевожу...")
        self.root.config(cursor="watch")
        self.root.update_idletasks()

        try:
            translated = GoogleTranslator(source=source, target=target).translate(text)
            self.set_output(translated or "Не удалось получить перевод.")
            self.status.set("Перевод готов")
        except Exception as error:
            self.status.set("Ошибка перевода")
            messagebox.showerror(
                "Ошибка",
                "Не удалось выполнить перевод. Проверь подключение к интернету.\n\n"
                f"Подробности: {error}"
            )
        finally:
            self.root.config(cursor="")

    def swap_languages(self):
        source = self.source_lang.get()
        target = self.target_lang.get()

        if source == "Автоопределение":
            messagebox.showinfo(
                "Автоопределение",
                "Нельзя поменять местами автоопределение и язык. Выбери исходный язык вручную."
            )
            return

        self.source_lang.set(target)
        self.target_lang.set(source)

        old_input = self.input_text.get("1.0", "end").strip()
        old_output = self.output_text.get("1.0", "end").strip()
        self.input_text.delete("1.0", "end")
        self.input_text.insert("1.0", old_output)
        self.set_output(old_input)

    def copy_translation(self):
        text = self.output_text.get("1.0", "end").strip()
        if not text:
            messagebox.showinfo("Пусто", "Сначала выполни перевод.")
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        self.status.set("Перевод скопирован")

    def clear(self):
        self.input_text.delete("1.0", "end")
        self.set_output("")
        self.status.set("Поля очищены")


if __name__ == "__main__":
    root = tk.Tk()
    app = TranslatorApp(root)
    root.mainloop()
