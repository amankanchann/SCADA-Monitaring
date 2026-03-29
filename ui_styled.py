import tkinter as tk
from tkinter import ttk


def apply_style(root):
    style = ttk.Style(root)
    root.configure(bg="#4169E1")

    # Use a modern theme
    style.theme_use("clam")

    style.configure("TLabel", background="#4169E1", foreground="white", font=("Arial", 12))
    style.configure("TButton", background="#27408B", foreground="white", font=("Arial", 12), padding=6)
    style.configure("TProgressbar", thickness=20)

    # Create and return styled widgets
    title = tk.Label(root, text="SCADA Power Plant Monitor", font=("Arial", 16, "bold"), bg="#001f3f", fg="white")
    temp_label = ttk.Label(root, text="Boiler Temperature (°C)")
    temp_bar = ttk.Progressbar(root, length=400, maximum=1000)

    water_label = ttk.Label(root, text="Water Level (%)")
    water_bar = ttk.Progressbar(root, length=400, maximum=100)

    speed_label = ttk.Label(root, text="Turbine Speed (RPM)")
    speed_bar = ttk.Progressbar(root, length=400, maximum=3000)

    # Status Box Frame (white box with solid border)
    status_frame = tk.Frame(root, bg="#ffffff", bd=2, relief="solid")

    status_label = tk.Label(
        status_frame,
        text="✅ Status: Normal",
        font=("Arial", 12, "bold"),
        fg="green",
        bg="#ffffff",
        padx=10,
        pady=5
    )
    status_label.pack()

    start_btn = ttk.Button(root, text="Start Monitoring")
    stop_btn = ttk.Button(root, text="Stop Monitoring")
    reset_btn = ttk.Button(root, text="Reset")
    graph_btn = ttk.Button(root, text="Show Temp Graph")

    return {
        "title": title,
        "temp_label": temp_label,
        "temp_bar": temp_bar,
        "water_label": water_label,
        "water_bar": water_bar,
        "speed_label": speed_label,
        "speed_bar": speed_bar,
        "status_frame": status_frame,
        "status_label": status_label,
        "start_btn": start_btn,
        "stop_btn": stop_btn,
        "reset_btn": reset_btn,
        "graph_btn": graph_btn
    }
