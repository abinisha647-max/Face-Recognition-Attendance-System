import cv2
import os
import tkinter as tk
from tkinter import messagebox

# ---------------- DATASET FOLDER ---------------- #
dataset_path = "dataset"

if not os.path.exists(dataset_path):
    os.makedirs(dataset_path)

# ---------------- WINDOW ---------------- #
window = tk.Tk()
window.title("Register Student")
window.state('zoomed')
window.configure(bg="#0f172a")

# ---------------- TITLE ---------------- #
title = tk.Label(window,
                 text="Student Registration",
                 font=("Segoe UI", 16, "bold"),
                 bg="#0f172a",
                 fg="white")
title.pack(pady=20)

# ---------------- NAME INPUT ---------------- #
name_label = tk.Label(window, text="Enter Student Name",
                      bg="#0f172a", fg="white")
name_label.pack()

name_entry = tk.Entry(window, width=25)
name_entry.pack(pady=10)

# ---------------- CAPTURE FUNCTION ---------------- #
def capture_faces():
    name = name_entry.get()

    if name == "":
        messagebox.showerror("Error", "Please enter name")
        return

    cap = cv2.VideoCapture(0)

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        cv2.imshow("Capturing Face", frame)

        # Press 'c' to capture
        if cv2.waitKey(1) == ord('c'):
            file_path = os.path.join(dataset_path, f"{name}.jpg")
            cv2.imwrite(file_path, frame)
            break

        # Press 'q' to quit without saving
        if cv2.waitKey(1) == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    messagebox.showinfo("Success", f"{name} registered successfully!")

# ---------------- BUTTON ---------------- #
capture_btn = tk.Button(window,
                        text="Capture Face",
                        command=capture_faces,
                        bg="#22c55e",
                        fg="white",
                        width=15,
                        height=2)
capture_btn.pack(pady=20)

# ---------------- RUN ---------------- #
window.mainloop()