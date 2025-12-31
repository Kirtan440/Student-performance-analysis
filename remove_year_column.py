<<<<<<< HEAD
import sqlite3

conn = sqlite3.connect("student.db")
cur = conn.cursor()

# 1. Create new table WITHOUT year
cur.execute("""
CREATE TABLE students_new (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE,
    roll_no TEXT,
    department TEXT,
    course TEXT,
    semester INTEGER,
    password TEXT
)
""")

# 2. Copy data (excluding year)
cur.execute("""
INSERT INTO students_new
(name, email, roll_no, department, course, semester, password)
SELECT name, email, roll_no, department, course, semester, password
FROM students
""")

# 3. Delete old table
cur.execute("DROP TABLE students")

# 4. Rename new table
cur.execute("ALTER TABLE students_new RENAME TO students")

conn.commit()
conn.close()

print("academic year column removed successfully")
=======
import sqlite3

conn = sqlite3.connect("student.db")
cur = conn.cursor()

# 1. Create new table WITHOUT year
cur.execute("""
CREATE TABLE students_new (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT UNIQUE,
    roll_no TEXT,
    department TEXT,
    course TEXT,
    semester INTEGER,
    password TEXT
)
""")

# 2. Copy data (excluding year)
cur.execute("""
INSERT INTO students_new
(name, email, roll_no, department, course, semester, password)
SELECT name, email, roll_no, department, course, semester, password
FROM students
""")

# 3. Delete old table
cur.execute("DROP TABLE students")

# 4. Rename new table
cur.execute("ALTER TABLE students_new RENAME TO students")

conn.commit()
conn.close()

print("academic year column removed successfully")
>>>>>>> 0e2d540 (initial commit)
