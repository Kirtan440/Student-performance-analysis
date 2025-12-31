import pandas as pd
from sklearn.linear_model import LogisticRegression
import pickle

df = pd.read_csv("student_ml_data.csv")

# 🔴 SAFETY CHECK
if df.empty:
    print("Dataset is empty. Using sample training data.")

    df = pd.DataFrame({
        "avg_marks": [35, 55, 70, 80, 45, 60],
        "attendance": [60, 70, 85, 90, 65, 80],
        "semester": [1, 2, 3, 4, 2, 3],
        "result": [0, 1, 1, 1, 0, 1]
    })

X = df[["avg_marks", "attendance", "semester"]]
y = df["result"]

model = LogisticRegression()
model.fit(X, y)

with open("student_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("ML model trained and saved successfully")
