<<<<<<< HEAD
import sqlite3

conn = sqlite3.connect("student.db")
cur = conn.cursor()

# Fetch all students
cur.execute("SELECT * FROM students")
rows = cur.fetchall()

print("Students table data:\n")
for row in rows:
    print(row)

conn.close()
=======
import sqlite3

conn = sqlite3.connect("student.db")
cur = conn.cursor()

# Fetch all students
cur.execute("SELECT * FROM students")
rows = cur.fetchall()

print("Students table data:\n")
for row in rows:
    print(row)

conn.close()
>>>>>>> 0e2d540 (initial commit)
