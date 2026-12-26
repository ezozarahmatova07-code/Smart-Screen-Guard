
import psutil
import tkinter as tk

games = [
    "notepad.exe",
    "calculator.exe"
]

root = tk.Tk()
root.withdraw()

overlay = None
dismissed = False
previously_detected = False


def show_black_screen():
    global overlay

    if overlay is not None:
        return

    overlay = tk.Toplevel(root)
    overlay.configure(bg="black")
    overlay.attributes("-fullscreen", True)
    overlay.attributes("-topmost", True)

    message = tk.Label(
        overlay,
        text="O'YIN ANIQLANDI!\n\n"
             "Iltimos, tanaffus qiling.\n\n"
             "Chiqish uchun ESC bosing.",
        font=("Arial", 24, "bold"),
        fg="white",
        bg="black"
    )
    message.pack(expand=True)

    overlay.bind("<Escape>", close_overlay)


def close_overlay(event=None):
    global overlay, dismissed

    dismissed = True

    if overlay is not None:
        overlay.destroy()
        overlay = None


def check_games():
    global dismissed, previously_detected, overlay

    found = False

    for process in psutil.process_iter(["name"]):
        try:
            name = process.info["name"]

            if name and name.lower() in games:
                found = True
                break

        except (psutil.NoSuchProcess,
                psutil.AccessDenied):
            continue

    if found:
        if not previously_detected:
            dismissed = False

        if not dismissed:
            show_black_screen()

    else:
        dismissed = False

        if overlay is not None:
            overlay.destroy()
            overlay = None

    previously_detected = found

    root.after(2000, check_games)


print("SMART SCREEN GUARD ISHGA TUSHDI!")
print("Notepad dasturi kuzatilmoqda...")

check_games()
root.mainloop()