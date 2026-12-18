import tkinter as tk
from tkinter import messagebox


root = tk.Tk()
root.title("Перевод величин")
root.geometry("430x470")
root.resizable(False, False)
root.configure(bg="#171717")


BG = "#171717"
PANEL = "#222222"
BUTTON = "#8B5CF6"
BUTTON_ACTIVE = "#A78BFA"
TEXT = "#FFFFFF"


def convert():
    """Проверяет введённое значение и переводит его в выбранную единицу."""
    try:
        value = float(value_entry.get().replace(",", "."))

        if value < 0:
            messagebox.showwarning("Ошибка", "Введите неотрицательное значение.")
            return

        category = category_var.get()
        source = from_var.get()
        target = to_var.get()

        if category == "Длина":
            units = {
                "Миллиметры": 0.001,
                "Сантиметры": 0.01,
                "Метры": 1,
                "Километры": 1000
            }
        elif category == "Масса":
            units = {
                "Миллиграммы": 0.000001,
                "Граммы": 0.001,
                "Килограммы": 1,
                "Тонны": 1000
            }
        else:
            units = {
                "Миллилитры": 0.001,
                "Литры": 1,
                "Кубические метры": 1000
            }

        result = value * units[source] / units[target]
        result_label.config(text=f"Результат: {result:.6g} {target.lower()}")

    except ValueError:
        messagebox.showwarning("Ошибка", "Введите корректное число.")


def update_units(*args):
    """Меняет доступные единицы измерения в зависимости от категории."""
    category = category_var.get()

    if category == "Длина":
        options = ["Миллиметры", "Сантиметры", "Метры", "Километры"]
    elif category == "Масса":
        options = ["Миллиграммы", "Граммы", "Килограммы", "Тонны"]
    else:
        options = ["Миллилитры", "Литры", "Кубические метры"]

    from_menu = from_option["menu"]
    to_menu = to_option["menu"]

    from_menu.delete(0, "end")
    to_menu.delete(0, "end")

    for option in options:
        from_menu.add_command(
            label=option,
            command=lambda value=option: from_var.set(value)
        )
        to_menu.add_command(
            label=option,
            command=lambda value=option: to_var.set(value)
        )

    from_var.set(options[0])
    to_var.set(options[1])


title = tk.Label(
    root,
    text="ПЕРЕВОД ВЕЛИЧИН",
    font=("Arial", 20, "bold"),
    bg=BG,
    fg=BUTTON
)
title.pack(pady=20)


category_label = tk.Label(
    root,
    text="Выберите категорию:",
    font=("Arial", 12),
    bg=BG,
    fg=TEXT
)
category_label.pack(pady=5)


category_var = tk.StringVar(value="Длина")

category_option = tk.OptionMenu(
    root,
    category_var,
    "Длина",
    "Масса",
    "Объём"
)
category_option.config(
    font=("Arial", 12),
    bg=PANEL,
    fg=TEXT,
    activebackground=BUTTON_ACTIVE,
    relief="flat",
    width=20
)
category_option.pack(pady=5)


value_label = tk.Label(
    root,
    text="Введите значение:",
    font=("Arial", 12),
    bg=BG,
    fg=TEXT
)
value_label.pack(pady=8)


value_entry = tk.Entry(
    root,
    font=("Arial", 16),
    justify="center",
    bg=PANEL,
    fg=TEXT,
    insertbackground=TEXT,
    relief="flat"
)
value_entry.pack(fill="x", padx=35, ipady=8)


units_frame = tk.Frame(root, bg=BG)
units_frame.pack(pady=15)


from_var = tk.StringVar()
to_var = tk.StringVar()


from_label = tk.Label(
    units_frame,
    text="Из единицы:",
    font=("Arial", 11),
    bg=BG,
    fg=TEXT
)
from_label.grid(row=0, column=0, padx=8, pady=5)


to_label = tk.Label(
    units_frame,
    text="В единицу:",
    font=("Arial", 11),
    bg=BG,
    fg=TEXT
)
to_label.grid(row=0, column=1, padx=8, pady=5)


from_option = tk.OptionMenu(units_frame, from_var, "")
from_option.config(
    font=("Arial", 10),
    bg=PANEL,
    fg=TEXT,
    activebackground=BUTTON_ACTIVE,
    relief="flat",
    width=15
)
from_option.grid(row=1, column=0, padx=8)


to_option = tk.OptionMenu(units_frame, to_var, "")
to_option.config(
    font=("Arial", 10),
    bg=PANEL,
    fg=TEXT,
    activebackground=BUTTON_ACTIVE,
    relief="flat",
    width=15
)
to_option.grid(row=1, column=1, padx=8)


convert_button = tk.Button(
    root,
    text="Перевести",
    font=("Arial", 13, "bold"),
    bg=BUTTON,
    fg=TEXT,
    activebackground=BUTTON_ACTIVE,
    relief="flat",
    command=convert
)
convert_button.pack(fill="x", padx=35, pady=15, ipady=8)


result_label = tk.Label(
    root,
    text="Результат появится здесь",
    font=("Arial", 13, "bold"),
    bg=BG,
    fg="#22C55E"
)
result_label.pack(pady=15)


category_var.trace_add("write", update_units)
update_units()

root.mainloop()
