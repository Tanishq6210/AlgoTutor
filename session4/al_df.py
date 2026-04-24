import pandas as pd
import numpy as np


# ===============================
# STEP 1: Read Dataset
# ===============================

df = pd.read_csv("students.csv")

print(df.head())


# ===============================
# STEP 2: Inspect Dataset
# ===============================

# print("Dataset Info:")

# print(df.info())
# print("\nDataset Description:")
# print(df.describe())


# ===============================
# STEP 3: Remove Duplicates
# ===============================

# df.drop_duplicates(inplace=True)


# ===============================
# STEP 4: Handle Missing Values
# ===============================

df["weight"] = df["weight"].fillna(df["weight"].mean())
df["height"] = df["height"].fillna(df["height"].mean())

    
# ===============================
# STEP 5: Clean Name Column
# ===============================

# df["name"] = df["name"].str.strip().str.title()


# # ===============================
# # STEP 6: BMI Calculation
# # ===============================

df["BMI"] = df["weight"] / np.square(df["height"])

print(df.head())
# # ===============================
# # STEP 7: Total Marks
# # ===============================

subjects = [
    "subject1",
    "subject2",
    "subject3",
    "subject4",
    "subject5"
]

df["total_marks"] = df[subjects].sum(axis=1)


# # ===============================
# # STEP 8: Percentage
# # ===============================

df["percentage"] = df["total_marks"] / 5


# # ===============================
# # STEP 9: Grade Assignment
# # ===============================

df["grade"] = np.where(df["percentage"] >= 90, "A", np.where(df["percentage"] >= 80, "B", "C"))


print(df.head())

# # ===============================
# # STEP 10: Save JSON Output
# # ===============================

df.to_json(
    "processed_students.json",
    orient="records",
    indent=4
)

print("Pipeline Completed Successfully ✅")