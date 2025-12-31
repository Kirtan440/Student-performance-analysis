<<<<<<< HEAD
import sqlite3

DB_NAME = "student.db"

conn = sqlite3.connect(DB_NAME)
cur = conn.cursor()

def add_column(column_sql, column_name):
    try:
        cur.execute(column_sql)
        print(f"{column_name} column added successfully")
    except sqlite3.OperationalError as e:
        if "duplicate column name" in str(e):
            print(f"{column_name} column already exists")
        else:
            print(f"Error adding {column_name}: {e}")

# Add course column
add_column(
    "ALTER TABLE students ADD COLUMN course TEXT",
    "course"
)

# Add semester column
add_column(
    "ALTER TABLE students ADD COLUMN semester INTEGER",
    "semester"
)

conn.commit()
conn.close()

print("Student table update completed.")
=======
import sqlite3

DB_NAME = "student.db"

conn = sqlite3.connect(DB_NAME)
cur = conn.cursor()

def add_column(column_sql, column_name):
    try:
        cur.execute(column_sql)
        print(f"{column_name} column added successfully")
    except sqlite3.OperationalError as e:
        if "duplicate column name" in str(e):
            print(f"{column_name} column already exists")
        else:
            print(f"Error adding {column_name}: {e}")

# Add course column
add_column(
    "ALTER TABLE students ADD COLUMN course TEXT",
    "course"
)

# Add semester column
add_column(
    "ALTER TABLE students ADD COLUMN semester INTEGER",
    "semester"
)

conn.commit()
conn.close()

print("Student table update completed.")
>>>>>>> 0e2d540 (initial commit)
