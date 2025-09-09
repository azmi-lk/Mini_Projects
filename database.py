import sqlite3
from reminder import Reminder

DB_NAME = "medicine_reminder.db"

# Initialize DB and table
conn = sqlite3.connect(DB_NAME)
cursor = conn.cursor()
cursor.execute('''
CREATE TABLE IF NOT EXISTS reminders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    dosage TEXT,
    time_str TEXT
)
''')
conn.commit()

def save_reminder(reminder: Reminder):
    cursor.execute(
        "INSERT INTO reminders (name, dosage, time_str) VALUES (?, ?, ?)",
        (reminder.name, reminder.dosage, reminder.time_str)
    )
    conn.commit()

def load_reminders():
    cursor.execute("SELECT name, dosage, time_str FROM reminders")
    rows = cursor.fetchall()
    return [Reminder(name, dosage, time_str) for name, dosage, time_str in rows]
