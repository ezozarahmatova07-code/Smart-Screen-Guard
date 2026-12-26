
import csv
import os
import time
from datetime import datetime

import psutil
import win32gui
import win32process

# Loyiha papkasi
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_FILE = os.path.join(BASE_DIR, "data", "app_usage.csv")

# Dastur nomlarini standartlashtirish
APP_NAMES = {
    "code.exe": "vscode",
    "msedge.exe": "edge",
    "winword.exe": "word",
    "excel.exe": "excel",
    "chrome.exe": "chrome",
    "telegram.exe": "telegram",
    "snippingtool.exe": "snippingtool",
    "robloxplayerbeta.exe": "roblox",
    "minecraft.windows.exe": "minecraft",
    "fortniteclient-win64-shipping.exe": "fortnite",
    "gta5.exe": "gta5",
    "valorant-win64-shipping.exe": "valorant"
}

def get_active_app():
    """Faol oynadagi dastur nomini aniqlaydi."""
    try:
        window = win32gui.GetForegroundWindow()

        if not window:
            return None

        _, process_id = win32process.GetWindowThreadProcessId(window)

        process = psutil.Process(process_id)
        app_name = process.name().lower()

        return APP_NAMES.get(app_name, app_name)

    except (
        psutil.NoSuchProcess,
        psutil.AccessDenied,
        psutil.ZombieProcess
    ):
        return None


def save_usage(app_name, duration):
    """Faoliyat ma'lumotlarini CSV faylga saqlaydi."""

    if not app_name or duration < 1:
        return

    now = datetime.now()

    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)

    file_exists = os.path.exists(DATA_FILE)

    with open(DATA_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize(DATA_FILE) == 0:
            writer.writerow([
                "app_name",
                "usage_seconds",
                "session_hour",
                "is_weekend",
                "label"
            ])

        writer.writerow([
            app_name,
            round(duration),
            now.hour,
            int(now.weekday() >= 5),
            ""
        ])

    print(f"SAQLANDI: {app_name} - {round(duration)} soniya")


def start_collection():
    print("=" * 45)
    print("       SMART SCREEN GUARD")
    print("=" * 45)
    print("Monitoring boshlandi!")
    print("To'xtatish: CTRL + C\n")

    current_app = None
    start_time = time.monotonic()
    last_save_time = start_time

    try:
        while True:
            now_monotonic = time.monotonic()
            active_app = get_active_app()

            # Faol dastur o'zgarsa
            if active_app != current_app:

                if current_app:
                    duration = now_monotonic - start_time
                    save_usage(current_app, duration)

                current_app = active_app
                start_time = now_monotonic
                last_save_time = now_monotonic

                if current_app:
                    print(f"Faol dastur: {current_app}")

            # Uzoq sessiyalarni har 60 soniyada saqlash
            elif current_app and now_monotonic - last_save_time >= 60:
                duration = now_monotonic - start_time
                save_usage(current_app, duration)

                start_time = now_monotonic
                last_save_time = now_monotonic

            time.sleep(2)

    except KeyboardInterrupt:
        if current_app:
            duration = time.monotonic() - start_time
            save_usage(current_app, duration)

        print("\nMonitoring to'xtatildi.")


if __name__ == "__main__":
    start_collection()