<<<<<<< HEAD
import sqlite3

conn = sqlite3.connect("student.db")
cur = conn.cursor()

# ================= ADMIN TABLE =================
cur.execute("""
CREATE TABLE IF NOT EXISTS admins (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE,
    password TEXT
)
""")

# ================= STUDENTS TABLE (FINAL) =================
cur.execute("""
CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    roll_no TEXT NOT NULL UNIQUE,
    email TEXT NOT NULL UNIQUE,
    course TEXT NOT NULL,
    semester INTEGER NOT NULL,
    password TEXT NOT NULL
)
""")

# ================= MARKS TABLE =================
cur.execute("""
CREATE TABLE IF NOT EXISTS marks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    subject TEXT,
    marks INTEGER,
    FOREIGN KEY(student_id) REFERENCES students(id)
)
""")

# ================= ATTENDANCE TABLE =================
cur.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    total_classes INTEGER,
    attended_classes INTEGER,
    FOREIGN KEY(student_id) REFERENCES students(id)
)
""")

conn.commit()
conn.close()

print("All tables created successfully (fresh database)")
=======
import sqlite3

conn = sqlite3.connect("student.db")
cur = conn.cursor()

# ================= ADMIN TABLE =================
cur.execute("""
CREATE TABLE IF NOT EXISTS admins (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE,
    password TEXT
)
""")

# ================= STUDENTS TABLE (FINAL) =================
cur.execute("""
CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    roll_no TEXT NOT NULL UNIQUE,
    email TEXT NOT NULL UNIQUE,
    course TEXT NOT NULL,
    semester INTEGER NOT NULL,
    password TEXT NOT NULL
)
""")

# ================= MARKS TABLE =================
cur.execute("""
CREATE TABLE IF NOT EXISTS marks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    subject TEXT,
    marks INTEGER,
    FOREIGN KEY(student_id) REFERENCES students(id)
)
""")

# ================= ATTENDANCE TABLE =================
cur.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    total_classes INTEGER,
    attended_classes INTEGER,
    FOREIGN KEY(student_id) REFERENCES students(id)
)
""")

conn.commit()
conn.close()

print("All tables created successfully (fresh database)")
>>>>>>> 0e2d540 (initial commit)
