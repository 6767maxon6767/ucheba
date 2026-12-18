import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.geometry("350x520")
root.resizable(False, False)
root.configure(bg="#171717")

expression = ""

BG = "#171717"
DISPLAY_BG = "#222222"
BUTTON_BG = "#303030"
PURPLE = "#8B5CF6"
PURPLE_HOVER = "#A78BFA"
TEXT = "#FFFFFF"


def update_display():
    display.config(text=expression if expression else "0")


def add_symbol(symbol):
    global expression
    expression += str(symbol)
    update_display()


def clear():
    global expression
    expression = ""
    update_display()


def delete():
    global expression
    expression = expression[:-1]
    update_display()


def calculate():
    global expression

    try:
        allowed = "0123456789+-*/.() %"

        if not expression or any(c not in allowed for c in expression):
            raise ValueError

        result = eval(expression, {"__builtins__": {}}, {})

        if isinstance(result, float) and result.is_integer():
            result = int(result)

        expression = str(result)
        update_display()

    except ZeroDivisionError:
        expression = ""
        display.config(text="Деление на 0!")
    except Exception:
        expression = ""
        display.config(text="Ошибка")


title = tk.Label(
    root,
    text="CALCULATOR",
    font=("Arial", 16, "bold"),
    bg=BG,
    fg=PURPLE
)
title.pack(pady=15)


display = tk.Label(
    root,
    text="0",
    font=("Arial", 28),
    bg=DISPLAY_BG,
    fg=TEXT,
    anchor="e",
    padx=15,
    height=2
)
display.pack(fill="x", padx=15, pady=10)


buttons = [
    ["C", "⌫", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "(", "="]
]

frame = tk.Frame(root, bg=BG)
frame.pack(expand=True, fill="both", padx=12, pady=10)


def button_action(value):
    if value == "C":
        clear()
    elif value == "⌫":
        delete()
    elif value == "=":
        calculate()
    else:
        add_symbol(value)


for row_index, row in enumerate(buttons):
    for col_index, value in enumerate(row):

        color = PURPLE if value in ["=", "+", "-", "*", "/"] else BUTTON_BG

        button = tk.Button(
            frame,
            text=value,
            font=("Arial", 18, "bold"),
            bg=color,
            fg=TEXT,
            activebackground=PURPLE_HOVER,
            activeforeground=TEXT,
            relief="flat",
            bd=0,
            command=lambda v=value: button_action(v)
        )

        button.grid(
            row=row_index,
            column=col_index,
            padx=4,
            pady=4,
            sticky="nsew"
        )


for i in range(5):
    frame.rowconfigure(i, weight=1)

for i in range(4):
    frame.columnconfigure(i, weight=1)


root.mainloop()
