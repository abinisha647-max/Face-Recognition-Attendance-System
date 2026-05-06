import pandas as pd
import matplotlib.pyplot as plt
import os
import calendar
import datetime
import matplotlib.patches as mpatches

# ---------------- LOAD FILE ---------------- #
folder = "reports"

files = [f for f in os.listdir(folder) if f.endswith(".xlsx")]

if not files:
    print("No data found")
    exit()

latest_file = sorted(files)[-1]
file_path = os.path.join(folder, latest_file)

df = pd.read_excel(file_path, engine="openpyxl")

# ---------------- SELECT STUDENT ---------------- #
print("Students List:")
for i, name in enumerate(df["Student"]):
    print(f"{i+1}. {name}")

user_input = input("Enter student number or name: ")

if user_input.isdigit():
    choice = int(user_input)
    student_name = df.loc[choice-1, "Student"]
else:
    student_name = user_input

data = df[df["Student"] == student_name]

if data.empty:
    print("Student not found!")
    exit()

data = data.iloc[0]

# ---------------- FULL MONTH ---------------- #
now = datetime.datetime.now()
num_days = calendar.monthrange(now.year, now.month)[1]

days = []
values = []
colors = []

present_days = 0

today = datetime.datetime.now().day

for i in range(1, num_days + 1):
    day = str(i).zfill(2)

    days.append(day)

    # 🚫 FUTURE DAYS → no bar
    if i > today:
        values.append(0)
        colors.append("white")   # invisible
        continue

    # ✅ PAST & TODAY
    if day in df.columns and data[day] == "P":
        values.append(50)
        colors.append("green")
        present_days += 1
    else:
        values.append(20)
        colors.append("red")

# ---------------- PERCENTAGE ---------------- #
percentage = (present_days / num_days) * 100

# ---------------- GRAPH ---------------- #
plt.figure()

plt.bar(days, values, color=colors)

plt.title(f"{student_name} - Full Month Attendance")
plt.xlabel("Days")
plt.ylabel("Attendance (%)")

plt.ylim(0, 100)
plt.xticks(rotation=90)

# Legend
green_patch = mpatches.Patch(color='green', label='Present')
red_patch = mpatches.Patch(color='red', label='Absent')
plt.legend(handles=[green_patch, red_patch])

plt.tight_layout()
plt.show()

# ---------------- RESULT ---------------- #
print(f"{student_name} Monthly Attendance: {round(percentage,2)}%")