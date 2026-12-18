import random
import tkinter as tk
from tkinter import ttk, messagebox


class RandomizerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Рандомайзер")
        self.root.geometry("420x430")
        self.root.resizable(False, False)

        self.minimum = tk.StringVar(value="1")
        self.maximum = tk.StringVar(value="100")
        self.count = tk.StringVar(value="1")

        main = ttk.Frame(root, padding=20)
        main.pack(fill="both", expand=True)

        ttk.Label(main, text="🎲 РАНДОМАЙЗЕР", font=("Arial", 18, "bold")).pack(pady=(0, 18))

        fields = ttk.Frame(main)
        fields.pack(fill="x")

        ttk.Label(fields, text="От:").grid(row=0, column=0, sticky="w", pady=6)
        ttk.Entry(fields, textvariable=self.minimum, width=15).grid(row=0, column=1, padx=8)

        ttk.Label(fields, text="До:").grid(row=1, column=0, sticky="w", pady=6)
        ttk.Entry(fields, textvariable=self.maximum, width=15).grid(row=1, column=1, padx=8)

        ttk.Label(fields, text="Количество чисел:").grid(row=2, column=0, sticky="w", pady=6)
        ttk.Entry(fields, textvariable=self.count, width=15).grid(row=2, column=1, padx=8)

        ttk.Button(main, text="Сгенерировать", command=self.generate).pack(fill="x", pady=18)

        self.result = tk.StringVar(value="Здесь появится результат")
        ttk.Label(
            main, textvariable=self.result, font=("Arial", 16, "bold"),
            foreground="#2463a6", wraplength=360, justify="center"
        ).pack(pady=12)

        ttk.Button(main, text="Скопировать результат", command=self.copy_result).pack(fill="x", pady=4)

        ttk.Label(main, text="История", font=("Arial", 11, "bold")).pack(anchor="w", pady=(16, 5))
        self.history = tk.Listbox(main, height=6)
        self.history.pack(fill="both", expand=True)

    def generate(self):
        try:
            low = int(self.minimum.get())
            high = int(self.maximum.get())
            amount = int(self.count.get())

            if low > high:
                raise ValueError("Начальное число не может быть больше конечного.")
            if amount < 1 or amount > 100:
                raise ValueError("Количество должно быть от 1 до 100.")

            numbers = [random.randint(low, high) for _ in range(amount)]
            output = ", ".join(map(str, numbers))
            self.result.set(output)
            self.history.insert(0, output)
        except ValueError as error:
            messagebox.showerror("Ошибка", str(error) or "Введите целые числа.")

    def copy_result(self):
        text = self.result.get()
        if text == "Здесь появится результат":
            return
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        self.root.update()
        messagebox.showinfo("Готово", "Результат скопирован!")


if __name__ == "__main__":
    window = tk.Tk()
    app = RandomizerApp(window)
    window.mainloop()
