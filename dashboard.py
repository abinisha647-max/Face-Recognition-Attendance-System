import tkinter as tk
import pandas as pd
import os
from datetime import datetime

# ---------------- WINDOW ---------------- #
window = tk.Tk()
window.title("Attendance Dashboard")

# FULL SCREEN
window.state('zoomed')

window.configure(bg="#0f172a")

# ---------------- TITLE ---------------- #
title = tk.Label(window,
                 text="Attendance Dashboard",
                 font=("Segoe UI", 18, "bold"),
                 bg="#0f172a",
                 fg="white")
title.pack(pady=20)

# ---------------- DATA LOAD FUNCTION ---------------- #
def load_data():
    folder = "reports"

    if not os.path.exists(folder):
        return 0, 0, 0

    files = [f for f in os.listdir(folder) if f.endswith(".xlsx")]

    if not files:
        return 0, 0, 0

    latest_file = sorted(files)[-1]
    file_path = os.path.join(folder, latest_file)

    df = pd.read_excel(file_path, engine='openpyxl')

    today = datetime.now().strftime("%d")

    total = len(df)
    present = (df[today] == "P").sum() if today in df.columns else 0
    absent = total - present

    return total, present, absent


# ---------------- UPDATE FUNCTION ---------------- #
def auto_refresh():
    total, present, absent = load_data()

    total_label.config(text=f"Total Students: {total}")
    present_label.config(text=f"Present: {present}")
    absent_label.config(text=f"Absent: {absent}")

# ---------------- LABELS ---------------- #
total_label = tk.Label(window, font=("Segoe UI", 12),
                       bg="#1e293b", fg="white", width=30, height=2)
total_label.pack(pady=10)

present_label = tk.Label(window, font=("Segoe UI", 12),
                         bg="#22c55e", fg="white", width=30, height=2)
present_label.pack(pady=10)

absent_label = tk.Label(window, font=("Segoe UI", 12),
                        bg="#ef4444", fg="white", width=30, height=2)
absent_label.pack(pady=10)

# ---------------- INITIAL LOAD ---------------- #
auto_refresh()

# ---------------- RUN ---------------- #
window.mainloop()