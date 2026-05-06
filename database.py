import sqlite3

# Connect / create DB
conn = sqlite3.connect("attendance.db")
cursor = conn.cursor()

# ---------------- STUDENT TABLE ---------------- #
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE
)
""")

# ---------------- ATTENDANCE TABLE ---------------- #
cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    date TEXT,
    time TEXT,
    status TEXT
)
""")

conn.commit()
conn.close()

print("✅ Database Ready")