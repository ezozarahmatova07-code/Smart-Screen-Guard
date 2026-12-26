
import psutil
import time

# Aniqlanishi kerak bo'lgan o'yinlar
games = [
    "RobloxPlayerBeta.exe",
    "Minecraft.Windows.exe",
    "FortniteClient-Win64-Shipping.exe",
    "GTA5.exe",
    "VALORANT-Win64-Shipping.exe"
]

print("SMART SCREEN GUARD ISHGA TUSHDI!")

while True:

    game_found = False

    for process in psutil.process_iter(["name"]):
        try:
            name = process.info["name"]

            if name and name in games:
                print("OGOHLANTIRISH!")
                print("O'yin aniqlandi:", name)

                game_found = True

        except (psutil.NoSuchProcess,
                psutil.AccessDenied):
            continue

    if not game_found:
        print("O'yin aniqlanmadi.")

    time.sleep(5)