# ===============================================================
# FINAL DATASET CHECK + SMART CLEANING (BASED ON YOUR REAL OUTPUT)
# File: clean_dataset_final.py
# Input : student_dropout.csv
# Output: cleaned_student_dropout.csv
# ===============================================================

import pandas as pd
import numpy as np

# ---------------------------------------------------------------
# LOAD DATASET
# ---------------------------------------------------------------
df = pd.read_csv("student_dropout.csv")

print("=" * 60)
print("ORIGINAL SHAPE :", df.shape)
print("=" * 60)

# ---------------------------------------------------------------
# CLEAN COLUMN NAMES
# ---------------------------------------------------------------
df.columns = (
    df.columns
    .str.strip()
    .str.replace(" ", "_")
    .str.replace("-", "_")
)

# ---------------------------------------------------------------
# REMOVE DUPLICATES
# ---------------------------------------------------------------
df = df.drop_duplicates()

# ---------------------------------------------------------------
# CHECK TARGET COLUMN
# ---------------------------------------------------------------
print("\nTarget Column Values:")
print(df["Dropped_Out"].value_counts())

# ---------------------------------------------------------------
# FIX TARGET COLUMN
# ---------------------------------------------------------------
df["Dropped_Out"] = df["Dropped_Out"].astype(str).str.lower().map({
    "true": 1,
    "false": 0
})

# ---------------------------------------------------------------
# HANDLE MISSING VALUES
# ---------------------------------------------------------------

# categorical
cat_cols = df.select_dtypes(include=["object", "string"]).columns

for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])

# numerical
num_cols = df.select_dtypes(include=["number"]).columns

for col in num_cols:
    df[col] = df[col].fillna(df[col].median())

# ---------------------------------------------------------------
# DROP LOW IMPORTANCE COLUMNS
# ---------------------------------------------------------------
drop_cols = [
    "School",
    "Guardian",
    "Reason_for_Choosing_School"
]

df.drop(columns=drop_cols, inplace=True, errors="ignore")

# ---------------------------------------------------------------
# BINARY CONVERSION
# ---------------------------------------------------------------
binary_map = {
    "Gender": {"M":1, "F":0},
    "Address": {"U":1, "R":0},
    "Family_Size": {"GT3":1, "LE3":0},
    "Parental_Status": {"T":1, "A":0}
}

for col in binary_map:
    if col in df.columns:
        df[col] = df[col].map(binary_map[col])

# ---------------------------------------------------------------
# YES / NO COLUMNS
# ---------------------------------------------------------------
yes_no_cols = [
    "School_Support",
    "Family_Support",
    "Extra_Paid_Class",
    "Extra_Curricular_Activities",
    "Attended_Nursery",
    "Wants_Higher_Education",
    "Internet_Access",
    "In_Relationship"
]

for col in yes_no_cols:
    if col in df.columns:
        df[col] = df[col].astype(str).str.lower().map({
            "yes":1,
            "no":0
        })

# ---------------------------------------------------------------
# FEATURE ENGINEERING
# ---------------------------------------------------------------

# Average grade
df["Average_Grade"] = (
    df["Grade_1"] +
    df["Grade_2"] +
    df["Final_Grade"]
) / 3

# Improvement
df["Grade_Improvement"] = df["Final_Grade"] - df["Grade_1"]

# Risk Score
df["Risk_Behaviour_Score"] = (
    df["Number_of_Failures"] +
    df["Number_of_Absences"] +
    df["Weekend_Alcohol_Consumption"] +
    df["Weekday_Alcohol_Consumption"]
)

# ---------------------------------------------------------------
# REMOVE OUTLIERS
# ---------------------------------------------------------------
df = df[df["Age"].between(10,30)]
df = df[df["Number_of_Absences"] <= 100]

# ---------------------------------------------------------------
# ONE HOT ENCODE REMAINING CATEGORICALS
# ---------------------------------------------------------------
remaining_cat = df.select_dtypes(include=["object", "string"]).columns

df = pd.get_dummies(df, columns=remaining_cat, drop_first=True)

# ---------------------------------------------------------------
# BOOL TO INT
# ---------------------------------------------------------------
for col in df.columns:
    if df[col].dtype == bool:
        df[col] = df[col].astype(int)

# ---------------------------------------------------------------
# FINAL NULL FIX
# ---------------------------------------------------------------
df = df.fillna(0)

# ---------------------------------------------------------------
# SAVE
# ---------------------------------------------------------------
df.to_csv("cleaned_student_dropout.csv", index=False)

# ---------------------------------------------------------------
# FINAL REPORT
# ---------------------------------------------------------------
print("\n" + "=" * 60)
print("CLEANING COMPLETE ✅")
print("FINAL SHAPE :", df.shape)
print("FILE SAVED : cleaned_student_dropout.csv")
print("=" * 60)

print("\nFinal Columns:\n")
print(df.columns.tolist())

print("\nFirst 5 Rows:\n")
print(df.head())