
import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os
import json
from datetime import date

# ==============================
# ASOSIY OYNA
# ==============================

root = tk.Tk()
root.title("Smart Screen Guard")
root.geometry("750x570")
root.configure(bg="#17172B")
root.resizable(False, False)

monitor_process = None
elapsed_seconds = 0
timer_job = None

# ==============================
# STATISTIKANI SAQLASH
# ==============================

stats_file = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "stats.json"
)

today = str(date.today())

try:
    with open(stats_file, "r", encoding="utf-8") as file:
        stats = json.load(file)

    if stats.get("date") == today:
        daily_total_seconds = stats.get("total_seconds", 0)
    else:
        daily_total_seconds = 0

except (FileNotFoundError, json.JSONDecodeError):
    daily_total_seconds = 0


def save_stats():
    data = {
        "date": today,
        "total_seconds": daily_total_seconds
    }

    with open(stats_file, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


# ==============================
# SARLAVHA
# ==============================

title = tk.Label(
    root,
    text="SMART SCREEN GUARD",
    font=("Arial", 23, "bold"),
    fg="white",
    bg="#17172B"
)
title.pack(pady=25)

subtitle = tk.Label(
    root,
    text="Computer Activity Protection System",
    font=("Arial", 11),
    fg="#A5A5C5",
    bg="#17172B"
)
subtitle.pack()


# ==============================
# HOLAT KARTASI
# ==============================

status_frame = tk.Frame(
    root,
    bg="#252541",
    padx=30,
    pady=20
)
status_frame.pack(pady=30, padx=50, fill="x")

status_title = tk.Label(
    status_frame,
    text="MONITORING STATUS",
    font=("Arial", 12, "bold"),
    fg="#A5A5C5",
    bg="#252541"
)
status_title.pack()

status_label = tk.Label(
    status_frame,
    text="STOPPED",
    font=("Arial", 22, "bold"),
    fg="#FF6464",
    bg="#252541"
)
status_label.pack(pady=10)


# Joriy monitoring vaqti
time_label = tk.Label(
    status_frame,
    text="Monitoring time: 00:00:00",
    font=("Arial", 14),
    fg="white",
    bg="#252541"
)
time_label.pack(pady=10)


# Kunlik umumiy vaqt
daily_label = tk.Label(
    status_frame,
    text="Today's total: 00:00:00",
    font=("Arial", 14, "bold"),
    fg="#52E0A0",
    bg="#252541"
)
daily_label.pack(pady=10)


# ==============================
# VAQTNI KO'RSATISH
# ==============================

def update_timer():
    global elapsed_seconds, timer_job
    global daily_total_seconds

    hours = elapsed_seconds // 3600
    minutes = (elapsed_seconds % 3600) // 60
    seconds = elapsed_seconds % 60

    time_label.config(
        text=f"Monitoring time: {hours:02}:{minutes:02}:{seconds:02}"
    )

    daily_hours = daily_total_seconds // 3600
    daily_minutes = (daily_total_seconds % 3600) // 60
    daily_seconds = daily_total_seconds % 60

    daily_label.config(
        text=f"Today's total: {daily_hours:02}:{daily_minutes:02}:{daily_seconds:02}"
    )

    elapsed_seconds += 1
    daily_total_seconds += 1

    save_stats()

    timer_job = root.after(1000, update_timer)


# ==============================
# KUZATISHNI BOSHLASH
# ==============================

def start_monitoring():
    global monitor_process, elapsed_seconds, timer_job

    if monitor_process is not None and monitor_process.poll() is None:
        messagebox.showinfo(
            "Ma'lumot",
            "Kuzatish allaqachon yoqilgan!"
        )
        return

    file_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "screen_guard.py"
    )

    if not os.path.exists(file_path):
        messagebox.showerror(
            "Xatolik",
            "screen_guard.py fayli topilmadi!"
        )
        return

    try:
        monitor_process = subprocess.Popen(
            [sys.executable, file_path]
        )
    except OSError as error:
        messagebox.showerror("Xatolik", str(error))
        return

    if timer_job is not None:
        root.after_cancel(timer_job)
        timer_job = None

    elapsed_seconds = 0

    status_label.config(
        text="RUNNING",
        fg="#52E0A0"
    )

    update_timer()


# ==============================
# KUZATISHNI TO'XTATISH
# ==============================

def stop_monitoring():
    global monitor_process, timer_job

    if monitor_process is not None and monitor_process.poll() is None:
        monitor_process.terminate()
        monitor_process.wait()

    monitor_process = None

    if timer_job is not None:
        root.after_cancel(timer_job)
        timer_job = None

    status_label.config(
        text="STOPPED",
        fg="#FF6464"
    )

    save_stats()


# ==============================
# TUGMALAR
# ==============================

button_frame = tk.Frame(
    root,
    bg="#17172B"
)
button_frame.pack(pady=10)

start_button = tk.Button(
    button_frame,
    text="START MONITORING",
    font=("Arial", 11, "bold"),
    bg="#6849D8",
    fg="white",
    activebackground="#8066E8",
    width=22,
    height=2,
    command=start_monitoring,
    cursor="hand2"
)
start_button.grid(row=0, column=0, padx=10)

stop_button = tk.Button(
    button_frame,
    text="STOP MONITORING",
    font=("Arial", 11, "bold"),
    bg="#D94B65",
    fg="white",
    activebackground="#EB657B",
    width=22,
    height=2,
    command=stop_monitoring,
    cursor="hand2"
)
stop_button.grid(row=0, column=1, padx=10)


# ==============================
# PASTKI MA'LUMOT
# ==============================

info = tk.Label(
    root,
    text="Protect your time. Control your screen.",
    font=("Arial", 10),
    fg="#A5A5C5",
    bg="#17172B"
)
info.pack(pady=25)


# ==============================
# DAS TURNI YOPISH
# ==============================

def close_dashboard():
    stop_monitoring()
    root.destroy()


root.protocol("WM_DELETE_WINDOW", close_dashboard)

# Dasturni ishga tushirish
save_stats()
root.mainloop()