import sqlite3
from werkzeug.security import generate_password_hash

def create_tables():
    con = sqlite3.connect("attendance.db")
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS admins (
        username TEXT PRIMARY KEY,
        password TEXT NOT NULL
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        roll_no TEXT UNIQUE NOT NULL,
        department TEXT NOT NULL
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS attendance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        attendance_date TEXT,
        status TEXT
    )
    """)

    cur.execute(
        "INSERT OR IGNORE INTO admins VALUES (?, ?)",
        ("admin", generate_password_hash("admin123"))
    )

    con.commit()
    con.close()

if __name__ == "__main__":
    create_tables()
    print("Database created successfully!")
