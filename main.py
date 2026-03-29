import tkinter as tk
from tkinter import ttk
import random
import time
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.animation import FuncAnimation
import matplotlib.pyplot as plt

from ui_styled import apply_style

root = tk.Tk()
root.title("SCADA Power Plant Monitor")
root.geometry("600x600")

# Global flags and data
monitoring = False
after_id = None
temp_data = []
water_data = []
speed_data = []
time_data = []
start_time = time.time()
ani = None
fig, ax = None, None

# Apply styled UI
widgets = apply_style(root)

# Pack widgets
widgets["title"].pack(pady=10)
widgets["temp_label"].pack()
widgets["temp_bar"].pack(pady=5)
widgets["water_label"].pack()
widgets["water_bar"].pack(pady=5)
widgets["speed_label"].pack()
widgets["speed_bar"].pack(pady=5)
widgets["status_frame"].pack(pady=10)
widgets["start_btn"].pack(pady=5)
widgets["stop_btn"].pack(pady=5)
widgets["reset_btn"].pack(pady=5)
widgets["graph_btn"].pack(pady=5)

# Control Functions
def update_data():
    global after_id, ani

    if not monitoring:
        return

    temp = random.randint(400, 700)
    water = random.randint(30, 100)
    speed = random.randint(1500, 3000)

    widgets["temp_bar"]["value"] = temp
    widgets["water_bar"]["value"] = water
    widgets["speed_bar"]["value"] = speed

    if temp > 600:
        widgets["status_label"].config(text="🔥 WARNING: Overheat!", foreground="red")
        flash_status("#ffcccc")  # Light red flashing
    elif water < 40:
        widgets["status_label"].config(text="💧 WARNING: Low Water!", foreground="blue")
        flash_status("#cce6ff")  # Light blue flashing
    else:
        widgets["status_label"].config(text="✅ Status: Normal", foreground="green", bg="#ffffff")

    current_time = time.time() - start_time
    time_data.append(current_time)
    temp_data.append(temp)
    water_data.append(water)
    speed_data.append(speed)

    if ani:
        ani.event_source.stop()

    if fig and ax:
        ani = FuncAnimation(fig, animate, interval=1000, repeat=False)
        ani.event_source.start()

    after_id = root.after(2000, update_data)

def animate(i):
    ax.clear()
    ax.plot(time_data, temp_data, color='red', label='Temperature (°C)')
    ax.set_title("Live Boiler Temperature")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Temperature (°C)")
    ax.legend(loc="upper right")
    ax.grid(True)
    fig.tight_layout()

def flash_status(bg_color, count=6):
    # Alternate background color between white and warning color
    def toggle():
        current = widgets["status_label"].cget("bg")
        new_color = "#ffffff" if current == bg_color else bg_color
        widgets["status_label"].config(bg=new_color)
        if count > 0:
            root.after(300, lambda: flash_status(bg_color, count - 1))
    toggle()


def show_graph():
    global fig, ax, ani

    if len(temp_data) == 0:
        return

    if fig is None or ax is None:
        fig, ax = plt.subplots()
        canvas = FigureCanvasTkAgg(fig, master=root)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    if ani is None:
        ani = FuncAnimation(fig, animate, interval=1000, repeat=False)

def start_monitoring():
    global monitoring
    if not monitoring:
        monitoring = True
        update_data()

def stop_monitoring():
    global monitoring, after_id, ani
    monitoring = False
    if after_id:
        root.after_cancel(after_id)
    if ani:
        ani.event_source.stop()

def reset_monitoring():
    stop_monitoring()
    widgets["temp_bar"]["value"] = 0
    widgets["water_bar"]["value"] = 0
    widgets["speed_bar"]["value"] = 0
    widgets["status_label"].config(text="", foreground="green", bg="#ffffff")
    temp_data.clear()
    water_data.clear()
    speed_data.clear()
    time_data.clear()

    for widget in root.winfo_children():
        if isinstance(widget, FigureCanvasTkAgg):
            widget.get_tk_widget().destroy()

# Assign button commands
widgets["start_btn"]["command"] = start_monitoring
widgets["stop_btn"]["command"] = stop_monitoring
widgets["reset_btn"]["command"] = reset_monitoring
widgets["graph_btn"]["command"] = show_graph

root.mainloop()
