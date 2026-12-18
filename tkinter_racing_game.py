import tkinter as tk
import random

# Простая 2D-гонка на Tkinter. Управление: ← → или A/D, пробел — заново.

WIDTH, HEIGHT = 500, 700
LANES = [150, 250, 350]
PLAYER_Y = 570
CAR_W, CAR_H = 46, 78

class RacingGame:
    def __init__(self, root):
        self.root = root
        root.title("Python Tkinter — Гонки")
        root.resizable(False, False)
        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#20252b", highlightthickness=0)
        self.canvas.pack()
        self.root.bind("<Left>", lambda e: self.move(-1))
        self.root.bind("<Right>", lambda e: self.move(1))
        self.root.bind("<a>", lambda e: self.move(-1))
        self.root.bind("<d>", lambda e: self.move(1))
        self.root.bind("<space>", lambda e: self.restart())
        self.restart()

    def restart(self):
        self.lane = 1
        self.obstacles = []
        self.score = 0
        self.speed = 6
        self.spawn_timer = 0
        self.game_over = False
        self.road_offset = 0
        self.draw()
        self.tick()

    def move(self, direction):
        if not self.game_over:
            self.lane = max(0, min(2, self.lane + direction))
            self.draw()

    def draw_car(self, x, y, color, tag):
        c = self.canvas
        c.create_rectangle(x-CAR_W/2, y-CAR_H/2, x+CAR_W/2, y+CAR_H/2,
                           fill=color, outline="#111820", width=2, tags=tag)
        c.create_rectangle(x-CAR_W/2+7, y-CAR_H/2+10, x+CAR_W/2-7, y-CAR_H/2+29,
                           fill="#a9d8e8", outline="", tags=tag)
        c.create_rectangle(x-CAR_W/2+7, y+CAR_H/2-25, x+CAR_W/2-7, y+CAR_H/2-9,
                           fill="#a9d8e8", outline="", tags=tag)
        # Фары и колёса
        for wx in (x-CAR_W/2-3, x+CAR_W/2-3):
            c.create_rectangle(wx, y-27, wx+6, y-12, fill="#090b0d", outline="", tags=tag)
            c.create_rectangle(wx, y+12, wx+6, y+27, fill="#090b0d", outline="", tags=tag)
        c.create_rectangle(x-14, y-3, x+14, y+5, fill="#222831", outline="", tags=tag)

    def draw(self):
        c = self.canvas
        c.delete("all")
        # Обочины и дорога
        c.create_rectangle(0, 0, WIDTH, HEIGHT, fill="#276b3b", outline="")
        c.create_rectangle(75, 0, 425, HEIGHT, fill="#353a40", outline="")
        c.create_line(75, 0, 75, HEIGHT, fill="#eeeeee", width=5)
        c.create_line(425, 0, 425, HEIGHT, fill="#eeeeee", width=5)
        # Разметка полос
        for x in (191, 309):
            for y in range(-80 + self.road_offset, HEIGHT, 120):
                c.create_rectangle(x-3, y, x+3, y+58, fill="#f3f3f3", outline="")
        self.road_offset = (self.road_offset + self.speed) % 120

        for i, (x, y, color) in enumerate(self.obstacles):
            self.draw_car(x, y, color, f"obs{i}")
        self.draw_car(LANES[self.lane], PLAYER_Y, "#e53935", "player")
        c.create_text(15, 15, anchor="nw", text=f"Счёт: {self.score}", fill="white",
                      font=("Arial", 16, "bold"))
        c.create_text(WIDTH-15, 15, anchor="ne", text=f"Скорость: {self.speed}", fill="white",
                      font=("Arial", 12, "bold"))

        if self.game_over:
            c.create_rectangle(55, 250, 445, 440, fill="#111820", outline="#ffffff", width=2)
            c.create_text(WIDTH/2, 295, text="АВАРИЯ!", fill="#ff5252", font=("Arial", 30, "bold"))
            c.create_text(WIDTH/2, 345, text=f"Ваш счёт: {self.score}", fill="white", font=("Arial", 18))
            c.create_text(WIDTH/2, 395, text="Нажми ПРОБЕЛ, чтобы начать заново", fill="white",
                          font=("Arial", 12))

    def tick(self):
        if self.game_over:
            return
        self.spawn_timer += 1
        if self.spawn_timer >= max(18, 48 - self.speed * 2):
            self.spawn_timer = 0
            lane = random.randrange(3)
            # Не создаём подряд слишком плотное препятствие в той же полосе
            self.obstacles.append((LANES[lane], -60, random.choice(["#1976d2", "#fbc02d", "#8e44ad"])))

        moved = []
        player_x = LANES[self.lane]
        for x, y, color in self.obstacles:
            y += self.speed
            if abs(x-player_x) < 48 and abs(y-PLAYER_Y) < 65:
                self.game_over = True
                self.draw()
                return
            if y < HEIGHT + 80:
                moved.append((x, y, color))
            else:
                self.score += 1
                if self.score % 8 == 0:
                    self.speed = min(14, self.speed + 1)
        self.obstacles = moved
        self.draw()
        self.root.after(30, self.tick)

if __name__ == "__main__":
    window = tk.Tk()
    RacingGame(window)
    window.mainloop()
