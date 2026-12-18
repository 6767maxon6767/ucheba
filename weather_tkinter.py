import json
import threading
import urllib.parse
import urllib.request
import tkinter as tk
from tkinter import ttk, messagebox


class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Погода")
        self.root.geometry("580x600")
        self.root.minsize(500, 500)
        self.city = tk.StringVar(value="Amsterdam")
        self.status = tk.StringVar(value="Введите город и нажмите «Узнать погоду».")
        self.build_ui()

    def build_ui(self):
        main = ttk.Frame(self.root, padding=18)
        main.pack(fill="both", expand=True)
        ttk.Label(main, text="ПОГОДА", font=("Arial", 22, "bold")).pack(pady=(0, 14))

        search = ttk.Frame(main)
        search.pack(fill="x")
        ttk.Entry(search, textvariable=self.city, font=("Arial", 12)).pack(
            side="left", fill="x", expand=True, ipady=6
        )
        self.search_button = ttk.Button(search, text="Узнать погоду", command=self.load_weather)
        self.search_button.pack(side="left", padx=(8, 0))

        self.city_label = ttk.Label(main, text="—", font=("Arial", 16, "bold"))
        self.city_label.pack(pady=(22, 4))
        self.temperature = ttk.Label(main, text="--°C", font=("Arial", 40, "bold"))
        self.temperature.pack()
        self.description = ttk.Label(main, text="Погода пока не загружена", font=("Arial", 12))
        self.description.pack(pady=(2, 18))

        details = ttk.LabelFrame(main, text="Сейчас", padding=12)
        details.pack(fill="x")
        self.feels = tk.StringVar(value="Ощущается как: —")
        self.wind = tk.StringVar(value="Ветер: —")
        self.humidity = tk.StringVar(value="Влажность: —")
        for variable in (self.feels, self.wind, self.humidity):
            ttk.Label(details, textvariable=variable, font=("Arial", 11)).pack(anchor="w", pady=3)

        ttk.Label(main, text="Прогноз на ближайшие дни", font=("Arial", 13, "bold")).pack(
            anchor="w", pady=(20, 8)
        )
        self.forecast = ttk.Frame(main)
        self.forecast.pack(fill="both", expand=True)
        ttk.Label(main, textvariable=self.status, foreground="#526579").pack(
            anchor="w", pady=(12, 0)
        )
        ttk.Label(main, text="Для получения актуальных данных требуется интернет.",
                  foreground="#777777", wraplength=520).pack(anchor="w", pady=(5, 0))

    def load_weather(self):
        city = self.city.get().strip()
        if not city:
            messagebox.showwarning("Нет города", "Введи название города.")
            return
        self.search_button.config(state="disabled")
        self.status.set("Загружаю прогноз...")
        threading.Thread(target=self.fetch_weather, args=(city,), daemon=True).start()

    def fetch_weather(self, city):
        try:
            url = f"https://wttr.in/{urllib.parse.quote(city)}?format=j1"
            request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(request, timeout=15) as response:
                data = json.loads(response.read().decode("utf-8"))

            current = data["current_condition"][0]
            nearest = data.get("nearest_area", [{}])[0]
            area = nearest.get("areaName", [{}])[0].get("value", city)
            country = nearest.get("country", [{}])[0].get("value", "")
            ru_desc = current.get("lang_ru", [{}])
            description = (ru_desc[0].get("value") if ru_desc and ru_desc[0].get("value")
                           else current.get("weatherDesc", [{}])[0].get("value", "Нет описания"))
            result = {
                "city": f"{area}, {country}" if country else area,
                "temp": current.get("temp_C", "?"),
                "description": description,
                "feels": current.get("FeelsLikeC", "?"),
                "wind": current.get("windspeedKmph", "?"),
                "humidity": current.get("humidity", "?"),
                "forecast": data.get("weather", [])[:3],
            }
            self.root.after(0, self.show_weather, result)
        except Exception as error:
            self.root.after(0, self.show_error, str(error))

    def show_weather(self, data):
        self.city_label.config(text=data["city"])
        self.temperature.config(text=f'{data["temp"]}°C')
        self.description.config(text=data["description"])
        self.feels.set(f'Ощущается как: {data["feels"]}°C')
        self.wind.set(f'Ветер: {data["wind"]} км/ч')
        self.humidity.set(f'Влажность: {data["humidity"]}%')

        for widget in self.forecast.winfo_children():
            widget.destroy()
        for day in data["forecast"]:
            hourly = day.get("hourly", [])
            middle = hourly[len(hourly) // 2] if hourly else {}
            ru = middle.get("lang_ru", [{}])
            desc = (ru[0].get("value") if ru and ru[0].get("value")
                    else middle.get("weatherDesc", [{}])[0].get("value", "—"))
            card = ttk.Frame(self.forecast, padding=8, relief="ridge")
            card.pack(side="left", fill="both", expand=True, padx=3)
            ttk.Label(card, text=day.get("date", ""), font=("Arial", 10, "bold")).pack()
            ttk.Label(card, text=f'{day.get("maxtempC", "?")}° / {day.get("mintempC", "?")}°C',
                      font=("Arial", 11)).pack(pady=5)
            ttk.Label(card, text=desc, wraplength=125, justify="center").pack()

        self.status.set("Погода обновлена")
        self.search_button.config(state="normal")

    def show_error(self, error):
        self.status.set("Не удалось загрузить погоду.")
        self.search_button.config(state="normal")
        messagebox.showerror(
            "Ошибка",
            "Не получилось получить прогноз. Проверь название города и интернет.\n\n"
            f"Подробности: {error}"
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()
