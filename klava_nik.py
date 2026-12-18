import tkinter as tk

class KeyboardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Клавиатура")
        self.root.configure(bg="#1e1e2e")
        self.root.resizable(False, False)

        self.shift = False
        self.caps = False

        self.display = tk.Entry(
            root, font=("Consolas", 20), justify="left",
            bg="#313244", fg="#cdd6f4", insertbackground="#cdd6f4",
            relief="flat", bd=0
        )
        self.display.pack(fill="x", padx=15, pady=(15, 10), ipady=10)

        self.keys_frame = tk.Frame(root, bg="#1e1e2e")
        self.keys_frame.pack(padx=10, pady=(0, 15))

        self.rows = [
            ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"],
            ["й", "ц", "у", "к", "е", "н", "г", "ш", "щ", "з", "х", "ъ"],
            ["ф", "ы", "в", "а", "п", "р", "о", "л", "д", "ж", "э"],
            ["Shift", "я", "ч", "с", "м", "и", "т", "ь", "б", "ю"],
            ["Space", "Backspace", "Enter"]
        ]

        self.shift_key = None
        self.caps_key = None
        self.build_keyboard()

    def build_keyboard(self):
        for widget in self.keys_frame.winfo_children():
            widget.destroy()

        for r, row in enumerate(self.rows):
            self.keys_frame.rowconfigure(r, weight=1)
            for c, key in enumerate(row):
                label = self.key_label(key)
                width = self.key_width(key)
                btn = tk.Button(
                    self.keys_frame, text=label, width=width,
                    font=("Segoe UI", 11),
                    bg="#45475a", fg="#cdd6f4",
                    activebackground="#89b4fa", activeforeground="#1e1e2e",
                    relief="flat", bd=0,
                    command=lambda k=key: self.press(k)
                )
                btn.grid(row=r, column=c, padx=2, pady=2, sticky="nsew")
                self.keys_frame.columnconfigure(c, weight=1)

                if key == "Shift":
                    self.shift_key = btn
                    self.update_shift_color()
                if key == "Space":
                    btn.config(text="␣")

    def key_label(self, key):
        if key == "Space":
            return "␣"
        if key in ("Shift", "Backspace", "Enter"):
            return key
        if self.caps:
            return key.upper() if not self.shift else key.lower()
        return key.upper() if self.shift else key

    def key_width(self, key):
        return {"Shift": 7, "Backspace": 11, "Enter": 7, "Space": 12}.get(key, 3)

    def press(self, key):
        if key == "Space":
            self.add_char(" ")
        elif key == "Backspace":
            self.backspace()
        elif key == "Enter":
            self.add_char("\n")  
        elif key == "Shift":
            self.shift = not self.shift
            self.build_keyboard()
        else:
            ch = self.key_label(key)
            self.add_char(ch)
            if self.shift:
                self.shift = False
                self.build_keyboard()

    def add_char(self, ch):
        self.display.insert(tk.END, ch)

    def backspace(self):
        text = self.display.get()
        if text:
            self.display.delete(len(text) - 1, tk.END)

    def update_shift_color(self):
        color = "#a6e3a1" if self.shift else "#45475a"
        if self.shift_key:
            self.shift_key.config(bg=color)


if __name__ == "__main__":
    root = tk.Tk()
    app = KeyboardApp(root)
    root.mainloop()
