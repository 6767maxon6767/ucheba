import tkinter as tk
from tkinter import messagebox
import random

# Игра «Бункер» — одиночная версия против компьютерных игроков.
# Управление осуществляется кнопками интерфейса.

WIDTH, HEIGHT = 900, 650

CATASTROPHES = [
    ("Метеоритный удар", "Поверхность почти полностью разрушена. Воздух загрязнён пылью.", "12 лет"),
    ("Глобальная пандемия", "Опасная инфекция быстро распространяется по планете.", "8 лет"),
    ("Ядерная зима", "Резкое похолодание и радиационное загрязнение.", "20 лет"),
    ("Восстание ИИ", "Автоматизированные системы вышли из-под контроля.", "15 лет"),
    ("Супервулкан", "Пепел закрыл солнце, урожаи почти исчезли.", "10 лет"),
    ("Климатический коллапс", "Большинство регионов стало непригодно для жизни.", "25 лет"),
]

PROFESSIONS = ["Врач", "Инженер", "Фермер", "Учитель", "Психолог", "Повар", "Электрик",
               "Программист", "Строитель", "Учёный", "Ветеринар", "Спасатель", "Механик",
               "Химик", "Водитель", "Геолог"]
AGES = ["19 лет", "23 года", "27 лет", "31 год", "36 лет", "42 года", "48 лет", "55 лет", "61 год"]
HEALTH = ["Отличное", "Хорошее", "Среднее", "Аллергия на пыль", "Слабое зрение",
          "Старая травма", "Астма (лёгкая форма)", "Крепкое здоровье"]
HOBBIES = ["Рыбалка", "Кулинария", "Радиотехника", "Садоводство", "Первая помощь",
           "Спорт", "Ремонт техники", "Шахматы", "Охота", "Чтение", "Выживание", "Рисование"]
CHARACTERS = ["Спокойный", "Лидер", "Замкнутый", "Оптимист", "Паникёр", "Практичный",
              "Упрямый", "Дружелюбный", "Рискованный", "Внимательный"]
ITEMS = ["Аптечка", "Набор инструментов", "Рация", "Фильтр для воды", "Запас семян",
         "Портативная плитка", "Карта местности", "Фонарик", "Книга по выживанию",
         "Палатка", "Рюкзак с припасами", "Генератор (малый)"]
FACTS = ["Умеет ориентироваться по звёздам", "Знает 3 языка", "Боится темноты",
         "Может чинить бытовую технику", "Не умеет плавать", "Хорошо ладит с детьми",
         "Знает основы медицины", "Быстро учится", "Служил волонтёром",
         "Умеет выращивать овощи", "Сильная память", "Не переносит одиночество"]

class Player:
    def __init__(self, name, human=False):
        self.name = name
        self.human = human
        self.cards = {
            "Профессия": random.choice(PROFESSIONS),
            "Возраст": random.choice(AGES),
            "Здоровье": random.choice(HEALTH),
            "Хобби": random.choice(HOBBIES),
            "Характер": random.choice(CHARACTERS),
            "Предмет": random.choice(ITEMS),
            "Факт": random.choice(FACTS),
        }
        self.alive = True
        self.revealed = set()

    def reveal(self):
        remaining = [k for k in self.cards if k not in self.revealed]
        if remaining:
            key = random.choice(remaining)
            self.revealed.add(key)
            return key, self.cards[key]
        return None, None

class BunkerGame:
    def __init__(self, root):
        self.root = root
        root.title("Бункер — игра на выживание")
        root.geometry(f"{WIDTH}x{HEIGHT}")
        root.minsize(800, 600)
        self.round_num = 1
        self.setup()

    def setup(self):
        self.catastrophe = random.choice(CATASTROPHES)
        self.players = [Player("Ты", True)] + [Player(n) for n in
                       ["Алекс", "Мария", "Игорь", "София", "Денис", "Ева", "Максим"]]
        random.shuffle(self.players[1:])
        self.capacity = 4
        self.excluded = []
        self.game_over = False
        self.build_ui()
        self.refresh()

    def build_ui(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        self.root.configure(bg="#18212b")

        top = tk.Frame(self.root, bg="#18212b")
        top.pack(fill="x", padx=14, pady=12)
        tk.Label(top, text="🏚️ БУНКЕР", font=("Arial", 24, "bold"), fg="#f4c95d",
                 bg="#18212b").pack(side="left")
        tk.Label(top, text=f"Мест в бункере: {self.capacity}  |  Раунд: {self.round_num}",
                 font=("Arial", 13, "bold"), fg="white", bg="#18212b").pack(side="right")

        cat = tk.LabelFrame(self.root, text="КАТАСТРОФА", font=("Arial", 11, "bold"),
                            fg="#f4c95d", bg="#263442", padx=10, pady=6)
        cat.pack(fill="x", padx=14, pady=(0, 10))
        tk.Label(cat, text=f"{self.catastrophe[0]} — выживание: {self.catastrophe[2]}",
                 font=("Arial", 14, "bold"), fg="white", bg="#263442").pack(anchor="w")
        tk.Label(cat, text=self.catastrophe[1], font=("Arial", 11), fg="#d7e1ea",
                 bg="#263442", wraplength=850, justify="left").pack(anchor="w")

        main = tk.Frame(self.root, bg="#18212b")
        main.pack(fill="both", expand=True, padx=14, pady=4)
        left = tk.Frame(main, bg="#263442")
        left.pack(side="left", fill="both", expand=True, padx=(0, 8))
        right = tk.Frame(main, bg="#263442")
        right.pack(side="right", fill="both", expand=True, padx=(8, 0))

        tk.Label(left, text="УЧАСТНИКИ", font=("Arial", 12, "bold"), fg="#f4c95d",
                 bg="#263442").pack(anchor="w", padx=10, pady=8)
        self.roster = tk.Listbox(left, font=("Arial", 11), bg="#1c2732", fg="white",
                                 selectbackground="#536d85", height=14)
        self.roster.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        self.roster.bind("<<ListboxSelect>>", self.show_selected)

        tk.Label(right, text="ТВОЯ КАРТОЧКА", font=("Arial", 12, "bold"), fg="#f4c95d",
                 bg="#263442").pack(anchor="w", padx=10, pady=8)
        self.card_text = tk.Text(right, height=13, wrap="word", font=("Arial", 11),
                                 bg="#1c2732", fg="white", relief="flat", padx=10, pady=8)
        self.card_text.pack(fill="both", expand=True, padx=10, pady=(0, 8))
        self.card_text.configure(state="disabled")

        buttons = tk.Frame(right, bg="#263442")
        buttons.pack(fill="x", padx=10, pady=(0, 10))
        self.reveal_btn = tk.Button(buttons, text="Раскрыть характеристику", command=self.reveal_card,
                                    bg="#d6a83c", fg="#17202a", font=("Arial", 10, "bold"))
        self.reveal_btn.pack(fill="x", pady=3)
        self.vote_btn = tk.Button(buttons, text="Голосование", command=self.vote,
                                  bg="#b94b4b", fg="white", font=("Arial", 10, "bold"))
        self.vote_btn.pack(fill="x", pady=3)
        self.next_btn = tk.Button(buttons, text="Следующий раунд", command=self.next_round,
                                  bg="#477b61", fg="white", font=("Arial", 10, "bold"))
        self.next_btn.pack(fill="x", pady=3)

        bottom = tk.Label(self.root, text="Выбирай участника в списке, раскрывай характеристики и голосуй.",
                          font=("Arial", 10), fg="#cbd5df", bg="#18212b")
        bottom.pack(pady=(0, 10))

    def refresh(self):
        self.roster.delete(0, tk.END)
        for p in self.players:
            status = "В бункере" if not p.alive else "В игре"
            if not p.alive:
                status = "Исключён"
            self.roster.insert(tk.END, f"{p.name}  —  {status}")
        self.roster.selection_clear(0, tk.END)
        self.roster.selection_set(0)
        self.show_player(self.players[0])

    def show_selected(self, event=None):
        selection = self.roster.curselection()
        if selection:
            self.show_player(self.players[selection[0]])

    def show_player(self, player):
        self.card_text.configure(state="normal")
        self.card_text.delete("1.0", tk.END)
        if player.human:
            self.card_text.insert(tk.END, f"Игрок: {player.name}\n\n")
            for key, value in player.cards.items():
                shown = value if key in player.revealed else "Скрыто"
                self.card_text.insert(tk.END, f"{key}: {shown}\n")
            self.card_text.insert(tk.END, "\nНажми «Раскрыть характеристику», чтобы открыть одну карту.")
        else:
            self.card_text.insert(tk.END, f"Игрок: {player.name}\n\n")
            self.card_text.insert(tk.END, "Характеристики соперника скрыты.\n")
            if player.alive:
                self.card_text.insert(tk.END, "Можно выбрать его для голосования.")
            else:
                self.card_text.insert(tk.END, "Этот участник уже исключён.")
        self.card_text.configure(state="disabled")

    def reveal_card(self):
        me = self.players[0]
        if not me.alive or self.game_over:
            return
        key, value = me.reveal()
        if key is None:
            messagebox.showinfo("Карточка", "Ты уже раскрыл все характеристики!")
        else:
            messagebox.showinfo("Новая характеристика", f"{key}: {value}")
        self.show_player(me)

    def vote(self):
        if self.game_over:
            return
        alive = [p for p in self.players if p.alive]
        if len(alive) <= self.capacity:
            self.finish()
            return
        selection = self.roster.curselection()
        if not selection:
            messagebox.showwarning("Голосование", "Выбери участника в списке.")
            return
        target = self.players[selection[0]]
        if not target.alive:
            messagebox.showwarning("Голосование", "Этот участник уже исключён.")
            return
        if target.human:
            messagebox.showwarning("Голосование", "Нельзя голосовать против себя!")
            return
        # Компьютерные игроки выбирают случайного живого участника; игрок задаёт цель.
        target.alive = False
        self.excluded.append(target.name)
        messagebox.showinfo("Результат голосования", f"Участник {target.name} исключён из группы.")
        self.round_num += 1
        self.refresh()
        if sum(p.alive for p in self.players) <= self.capacity:
            self.finish()

    def next_round(self):
        if self.game_over:
            return
        alive = [p for p in self.players if p.alive]
        if len(alive) <= self.capacity:
            self.finish()
            return
        # NPC делают условное голосование, исключая случайного NPC.
        candidates = [p for p in alive if not p.human]
        if candidates:
            out = random.choice(candidates)
            out.alive = False
            self.excluded.append(out.name)
            self.round_num += 1
            messagebox.showinfo("Раунд завершён", f"Компьютерные игроки исключили: {out.name}")
        self.refresh()
        if sum(p.alive for p in self.players) <= self.capacity:
            self.finish()

    def finish(self):
        self.game_over = True
        survivors = [p.name for p in self.players if p.alive]
        if self.players[0].alive:
            messagebox.showinfo("Победа!", "Ты попал в бункер!\n\nВыжившие: " + ", ".join(survivors))
        else:
            messagebox.showinfo("Игра окончена", "Ты не попал в бункер.\n\nВыжившие: " + ", ".join(survivors))
        self.reveal_btn.configure(state="disabled")
        self.vote_btn.configure(state="disabled")
        self.next_btn.configure(state="disabled")

if __name__ == "__main__":
    root = tk.Tk()
    app = BunkerGame(root)
    root.mainloop()
