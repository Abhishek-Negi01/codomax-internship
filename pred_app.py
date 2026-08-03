# ==========================================
# Student Score Prediction App
# ==========================================

import pandas as pd
from sklearn.linear_model import LinearRegression

# Load Dataset
df = pd.read_csv("day11_student_scores.csv")

# Features and Target
X = df[["Study_Hours"]]
y = df["Student_Score"]

# Train Model
model = LinearRegression()
model.fit(X, y)

print("=" * 40)
print(" Student Score Prediction App ")
print("=" * 40)

study_hours = float(input("Enter Study Hours: "))

if study_hours < 0:
    print("Study hours cannot be negative.")
else:
    predicted_score = model.predict([[study_hours]])
    print(f"\nPredicted Student Score: {predicted_score[0]:.2f}")