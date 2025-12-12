import tkinter as tk
from tkinter import ttk
from logic import TimeController

class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("WorldMeeting Clock")
        self.geometry("400x300")
        self.controller = TimeController()
        self.cities = ["Kyiv", "London", "New York", "Tokyo"]
        self.labels = {}
        self._init_ui()

    def _init_ui(self):
        ttk.Label(self, text="Планувальник зустрічей").pack(pady=10)
        self.slider = ttk.Scale(self, from_=-12, to=12, command=self.on_slider_change)
        self.slider.pack(pady=10)
        
        self.cities_frame = ttk.Frame(self)
        self.cities_frame.pack(pady=10, fill='x', padx=20)

        for city in self.cities:
            frame = ttk.Frame(self.cities_frame)
            frame.pack(fill='x', pady=2)
            ttk.Label(frame, text=city).pack(side='left')
            lbl_time = ttk.Label(frame, text="--:--")
            lbl_time.pack(side='right')
            self.labels[city] = lbl_time
        self.update_times(0)

    def on_slider_change(self, val):
        self.update_times(int(float(val)))

    def update_times(self, offset):
        for city in self.cities:
            time_str = self.controller.get_time_for_city(city, offset)
            lbl = self.labels[city]
            lbl.config(text=time_str)
            if self.controller.is_working_hour(time_str):
                lbl.config(foreground="green")
            else:
                lbl.config(foreground="black")