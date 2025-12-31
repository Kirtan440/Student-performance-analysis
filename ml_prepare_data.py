import sqlite3
import pandas as pd

conn = sqlite3.connect("student.db")

query = """
SELECT 
    s.id,
    AVG(m.marks) AS avg_marks,
    (a.attended_classes * 100.0 / a.total_classes) AS attendance,
    s.semester
FROM students s
JOIN marks m ON s.id = m.student_id
JOIN attendance a ON s.id = a.student_id
GROUP BY s.id
"""

df = pd.read_sql_query(query, conn)
conn.close()

# Create target column
df["result"] = df.apply(
    lambda x: 1 if x["avg_marks"] >= 40 and x["attendance"] >= 75 else 0,
    axis=1
)

print(df)

df.to_csv("student_ml_data.csv", index=False)
print("student_ml_data.csv created successfully")
