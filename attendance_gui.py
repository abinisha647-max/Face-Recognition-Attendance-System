import tkinter as tk
from tkinter import messagebox
import subprocess
import threading
import os
import tkinter.ttk as ttk

def open_register():
    subprocess.Popen(["python", "register_student.py"])

def open_dashboard():
    subprocess.Popen(["python", "dashboard.py"])

def open_graph():
    subprocess.Popen(["python", "graph_dashboard.py"])

# ---------------- COLORS ---------------- #
BG_COLOR = "#0f172a"
CARD_COLOR = "#1e293b"
PRIMARY = "#3b82f6"
SUCCESS = "#22c55e"
DANGER = "#ef4444"
TEXT = "#f1f5f9"
SUBTEXT = "#94a3b8"

running = False
detected_students = set()   # prevent duplicates

# ---------------- WINDOW ---------------- #
window = tk.Tk()
window.title("Face Recognition Attendance System")

# FULL SCREEN
window.state('zoomed')

window.configure(bg=BG_COLOR)

# ---------------- FUNCTIONS ---------------- #

def start_system():
    global running, detected_students

    if running:
        messagebox.showinfo("Info", "System already running!")
        return

    running = True
    detected_students.clear()

    # Clear table
    for item in table.get_children():
        table.delete(item)

    def task():
        global running

        process = subprocess.Popen(
            ["python", "attendance_system.py"],
            stdout=subprocess.PIPE,
            text=True
        )

        for line in process.stdout:
            line = line.strip()
            print(line)

            if "Detected:" in line:
                name = line.split(":")[1]

                if name not in detected_students:
                    detected_students.add(name)
                    table.insert("", "end", values=(name, "Present"))

        running = False

    threading.Thread(target=task).start()


def generate_pdf():
    if not os.path.exists("reports"):
        messagebox.showwarning("Warning", "No attendance data found!")
        return

    def task():
        try:
            subprocess.run(["python", "generate_report.py"], check=True)
            messagebox.showinfo("Success", "PDF Generated Successfully!")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    threading.Thread(target=task).start()


def exit_app():
    if messagebox.askokcancel("Exit", "Do you want to exit?"):
        window.destroy()


# ---------------- ROUNDED BUTTON ---------------- #

def create_rounded_button(parent, text, command, bg_color, hover_color):

    canvas = tk.Canvas(parent, width=260, height=55,
                       bg=parent["bg"], highlightthickness=0)

    canvas.config(cursor="hand2")

    radius = 25
    shapes = []

    shapes.append(canvas.create_oval(5, 5, 30, 30, fill=bg_color, outline=bg_color))
    shapes.append(canvas.create_oval(230, 5, 255, 30, fill=bg_color, outline=bg_color))
    shapes.append(canvas.create_oval(5, 25, 30, 50, fill=bg_color, outline=bg_color))
    shapes.append(canvas.create_oval(230, 25, 255, 50, fill=bg_color, outline=bg_color))

    shapes.append(canvas.create_rectangle(15, 5, 240, 50, fill=bg_color, outline=bg_color))
    shapes.append(canvas.create_rectangle(5, 15, 255, 40, fill=bg_color, outline=bg_color))

    canvas.create_text(130, 27, text=text,
                       fill="white",
                       font=("Segoe UI", 13, "bold"))

    def on_enter(e):
        for s in shapes:
            canvas.itemconfig(s, fill=hover_color, outline=hover_color)

    def on_leave(e):
        for s in shapes:
            canvas.itemconfig(s, fill=bg_color, outline=bg_color)

    def on_click(e):
        canvas.scale("all", 130, 27, 0.95, 0.95)

    def on_release(e):
        canvas.scale("all", 130, 27, 1/0.95, 1/0.95)
        command()

    canvas.bind("<Enter>", on_enter)
    canvas.bind("<Leave>", on_leave)
    canvas.bind("<ButtonPress-1>", on_click)
    canvas.bind("<ButtonRelease-1>", on_release)

    return canvas


# ---------------- HEADER ---------------- #

header = tk.Frame(window, bg=PRIMARY, height=70)
header.pack(fill="x")

title = tk.Label(header,
                 text="Face Recognition Attendance",
                 font=("Segoe UI", 16, "bold"),
                 bg=PRIMARY,
                 fg="white")
title.pack(pady=20)

# ---------------- CARD ---------------- #

card = tk.Frame(window, bg=CARD_COLOR)
card.pack(pady=20, padx=20, fill="both", expand=True)

subtitle = tk.Label(card,
                    text="Smart Attendance System",
                    font=("Segoe UI", 12),
                    bg=CARD_COLOR,
                    fg=SUBTEXT)
subtitle.pack(pady=10)

# ---------------- TABLE ---------------- #

table = ttk.Treeview(card, columns=("Name", "Status"), show="headings", height=4)

table.heading("Name", text="Student")
table.heading("Status", text="Status")

table.column("Name", width=200)
table.column("Status", width=150)

table.pack(pady=10)

# ---------------- BUTTONS ---------------- #

btn_frame = tk.Frame(card, bg=CARD_COLOR)
btn_frame.pack(pady=20)

start_btn = create_rounded_button(btn_frame,
                                  "▶ Start Attendance",
                                  start_system,
                                  SUCCESS,
                                  "#16a34a")

dashboard_btn = create_rounded_button(btn_frame,
                                      "📊 Dashboard",
                                      open_dashboard,
                                      "#8b5cf6",
                                      "#7c3aed")

report_btn = create_rounded_button(btn_frame,
                                   "📄 Generate PDF",
                                   generate_pdf,
                                   PRIMARY,
                                   "#2563eb")

graph_btn = create_rounded_button(btn_frame,
                                  "📊 Show Graph",
                                  open_graph,
                                  "#14b8a6",
                                  "#0d9488")

register_btn = create_rounded_button(btn_frame,
                                     "➕ Register Student",
                                     open_register,
                                     "#f59e0b",
                                     "#d97706")

exit_btn = create_rounded_button(btn_frame,
                                 "❌ Exit",
                                 exit_app,
                                 DANGER,
                                 "#dc2626")

start_btn.grid(row=0, column=0, padx=10, pady=10)
dashboard_btn.grid(row=0, column=1, padx=10, pady=10)

report_btn.grid(row=1, column=0, padx=10, pady=10)
graph_btn.grid(row=1, column=1, padx=10, pady=10)

register_btn.grid(row=2, column=0, padx=10, pady=10)
exit_btn.grid(row=2, column=1, padx=10, pady=10)

btn_frame.grid_columnconfigure(0, weight=1)
btn_frame.grid_columnconfigure(1, weight=1)

# ---------------- RUN ---------------- #

window.mainloop()