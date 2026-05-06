
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle
from reportlab.lib import colors
import pandas as pd
from datetime import datetime
import os

# ---------------- LOAD FILE ---------------- #

folder = "reports"
files = sorted(os.listdir(folder))

if len(files) == 0:
    print("No attendance file found!")
    exit()

file_path = os.path.join(folder, files[-1])
df = pd.read_excel(file_path)

today = datetime.now().strftime("%d")

if today not in df.columns:
    print("No attendance data for today!")
    exit()

# ---------------- PREPARE DATA ---------------- #

data = [["Student", "Status"]]
cell_colors = []

current_time = datetime.now().strftime("%I:%M:%S %p")

for index, row in df.iterrows():

    student = row["Student"]
    status = row[today]

    if status == "P":
        text = f"Present {current_time}"
        bg_color = colors.lightgreen
    else:
        text = "Absent"
        bg_color = colors.pink

    data.append([student, text])
    cell_colors.append(bg_color)

# ---------------- CREATE PDF ---------------- #

pdf_file = f"reports/attendance_report_{today}.pdf"

doc = SimpleDocTemplate(pdf_file)

table = Table(data)

# ---------------- STYLE ---------------- #

style = [
    ("BACKGROUND", (0,0), (-1,0), colors.grey),
    ("TEXTCOLOR",(0,0),(-1,0),colors.white),
    ("GRID",(0,0),(-1,-1),1,colors.black),
]

# Apply row colors
for i, color in enumerate(cell_colors):
    style.append(("BACKGROUND", (0, i+1), (-1, i+1), color))

table.setStyle(TableStyle(style))

# ---------------- BUILD ---------------- #

doc.build([table])

print("Colored PDF Generated:", pdf_file)