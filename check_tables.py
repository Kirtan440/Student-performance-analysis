import sqlite3
conn = sqlite3.connect("student.db")
cur = conn.cursor()
cur.execute("PRAGMA table_info(students)")
for row in cur.fetchall():
    print(row)
conn.close()
