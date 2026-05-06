import cv2
import os
import face_recognition
import numpy as np
import pandas as pd
from datetime import datetime
import calendar
from openpyxl import load_workbook
from openpyxl.styles import PatternFill
import sqlite3

# ---------------- LOAD DATASET ---------------- #
dataset_path = "dataset"

known_encodings = []
known_names = []

print("Loading student dataset...")

for file in os.listdir(dataset_path):
    path = os.path.join(dataset_path, file)
    img = face_recognition.load_image_file(path)

    encodings = face_recognition.face_encodings(img)

    if len(encodings) > 0:
        known_encodings.append(encodings[0])
        name = os.path.splitext(file)[0]
        known_names.append(name)
    else:
        print(f"Skipping {file} (No face detected)")

print("Dataset Loaded Successfully")

# ---------------- CAMERA ---------------- #
camera = cv2.VideoCapture(0, cv2.CAP_DSHOW)

attendance_list = []

print("Camera Started... Press 'q' to stop")

while True:

    ret, frame = camera.read()

    if not ret:
        print("Camera error!")
        break

    small_frame = cv2.resize(frame, (0, 0), fx=0.25, fy=0.25)
    rgb_small = cv2.cvtColor(small_frame, cv2.COLOR_BGR2RGB)

    faces = face_recognition.face_locations(rgb_small)
    encodings = face_recognition.face_encodings(rgb_small, faces)

    for encoding, face in zip(encodings, faces):

        matches = face_recognition.compare_faces(known_encodings, encoding)
        distances = face_recognition.face_distance(known_encodings, encoding)

        name = "Unknown"

        if len(distances) > 0:
            index = np.argmin(distances)
            if matches[index] and distances[index] < 0.5:
                name = known_names[index]

        # Scale back
        top, right, bottom, left = face
        top *= 4
        right *= 4
        bottom *= 4
        left *= 4

        color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)

        cv2.rectangle(frame, (left, top), (right, bottom), color, 2)
        cv2.putText(frame, name, (left, top - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.9, color, 2)

        # ---------------- DETECTION ---------------- #
        if name != "Unknown" and name not in attendance_list:

            attendance_list.append(name)
            print(f"Detected:{name}")

            # ---------------- DATABASE INSERT ---------------- #
            conn = sqlite3.connect("attendance.db")
            cursor = conn.cursor()

            now = datetime.now()
            date = now.strftime("%Y-%m-%d")
            time = now.strftime("%H:%M:%S")

            # Check duplicate
            cursor.execute("""
            SELECT * FROM attendance WHERE name=? AND date=?
            """, (name, date))

            data = cursor.fetchone()

            if not data:
                cursor.execute("""
                INSERT INTO attendance (name, date, time, status)
                VALUES (?, ?, ?, ?)
                """, (name, date, time, "Present"))

                conn.commit()

            conn.close()

    # Show date & time
    now = datetime.now()
    time_string = now.strftime("%Y-%m-%d %H:%M:%S")

    cv2.putText(frame, time_string, (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

    cv2.imshow("Face Recognition Attendance System", frame)

    if cv2.waitKey(1) == ord('q'):
        print("Stopping camera...")
        break

camera.release()
cv2.destroyAllWindows()

# ---------------- SAVE ATTENDANCE ---------------- #
print("Generating Attendance File...")

now = datetime.now()
day = now.strftime("%d")
month_name = now.strftime("%B")
year = now.strftime("%Y")

file = f"reports/attendance_{month_name}_{year}.xlsx"

students = list(set(known_names))  # remove duplicates

# ---------------- CREATE / UPDATE ---------------- #
if os.path.exists(file):

    df = pd.read_excel(file)

    for student in students:
        if student not in df["Student"].values:
            df = pd.concat([df, pd.DataFrame([{"Student": student}])], ignore_index=True)

else:
    num_days = calendar.monthrange(now.year, now.month)[1]
    columns = ["Student"] + [str(i).zfill(2) for i in range(1, num_days + 1)]

    df = pd.DataFrame(columns=columns)
    df["Student"] = students

# ---------------- MARK ATTENDANCE ---------------- #
if day not in df.columns:
    df[day] = "A"

for i, row in df.iterrows():
    student = row["Student"]

    if student in attendance_list:
        df.at[i, day] = "P"
    else:
        df.at[i, day] = "A"

# ---------------- SAVE EXCEL ---------------- #
if not os.path.exists("reports"):
    os.makedirs("reports")

df.to_excel(file, index=False)

print("Attendance Saved")

# ---------------- COLOR EXCEL ---------------- #
wb = load_workbook(file)
ws = wb.active

green = PatternFill(start_color="00FF00", end_color="00FF00", fill_type="solid")
red = PatternFill(start_color="FF0000", end_color="FF0000", fill_type="solid")

# Find today's column
col_index = None
for col in range(1, ws.max_column + 1):
    if ws.cell(row=1, column=col).value == day:
        col_index = col
        break

# Apply colors
for row in range(2, ws.max_row + 1):
    cell = ws.cell(row=row, column=col_index)

    if cell.value == "P":
        cell.fill = green
    else:
        cell.fill = red

wb.save(file)

print("Excel Colored Successfully")