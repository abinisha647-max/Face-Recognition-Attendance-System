import tkinter as tk
from tkinter import messagebox
import subprocess

# ---------------- WINDOW ---------------- #
login_window = tk.Tk()
login_window.title("Login - Attendance System")

# FULL SCREEN
login_window.state('zoomed')

login_window.configure(bg="#0f172a")

# ---------------- TITLE ---------------- #
title = tk.Label(login_window,
                 text="Login",
                 font=("Segoe UI", 18, "bold"),
                 bg="#0f172a",
                 fg="white")
title.pack(pady=20)

# ---------------- USERNAME ---------------- #
username_label = tk.Label(login_window,
                          text="Username",
                          bg="#0f172a",
                          fg="white")
username_label.pack()

username_entry = tk.Entry(login_window, width=25)
username_entry.pack(pady=5)

# ---------------- PASSWORD ---------------- #
password_label = tk.Label(login_window,
                          text="Password",
                          bg="#0f172a",
                          fg="white")
password_label.pack()

password_entry = tk.Entry(login_window, show="*", width=25)
password_entry.pack(pady=5)

# ---------------- LOGIN FUNCTION ---------------- #
def login():
    username = username_entry.get()
    password = password_entry.get()

    # Simple credentials (you can change)
    if username == "admin" and password == "1234":
        messagebox.showinfo("Success", "Login Successful!")

        login_window.destroy()

        # Open main GUI
        subprocess.run(["python", "attendance_gui.py"])

    else:
        messagebox.showerror("Error", "Invalid Username or Password")

# ---------------- BUTTON ---------------- #
login_btn = tk.Button(login_window,
                      text="Login",
                      command=login,
                      bg="#3b82f6",
                      fg="white",
                      width=15,
                      height=2)
login_btn.pack(pady=20)

# ---------------- RUN ---------------- #
login_window.mainloop()