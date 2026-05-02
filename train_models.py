# ===========================
# train_models.py (FINAL PRO VERSION)
# Realistic Accuracy + No Leakage
# Run: python train_models.py
# ===========================

import pandas as pd
import pickle

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC

from xgboost import XGBClassifier

# -------------------------------------------------
# LOAD DATASET
# -------------------------------------------------
df = pd.read_csv("cleaned_student_dropout.csv")

# -------------------------------------------------
# REMOVE LEAKAGE COLUMNS
# These columns make prediction unrealistically easy
# -------------------------------------------------
drop_cols = [
    "Final_Grade",
    "Grade_2",
    "Average_Grade",
    "Grade_Improvement"
]

# Target / Features
X = df.drop(["Dropped_Out"] + drop_cols, axis=1, errors="ignore")
y = df["Dropped_Out"]

print("=" * 70)
print("Dataset Shape :", X.shape)
print("Target Balance:")
print(y.value_counts())
print("=" * 70)

# -------------------------------------------------
# TRAIN TEST SPLIT
# -------------------------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# -------------------------------------------------
# MODELS
# -------------------------------------------------
models = {
    "logistic.pkl": LogisticRegression(max_iter=3000),

    "tree.pkl": DecisionTreeClassifier(
        max_depth=5,
        min_samples_split=10,
        random_state=42
    ),

    "rf.pkl": RandomForestClassifier(
        n_estimators=300,
        max_depth=8,
        random_state=42
    ),

    "gb.pkl": GradientBoostingClassifier(
        n_estimators=200,
        learning_rate=0.05,
        random_state=42
    ),

    "svm.pkl": SVC(
        probability=True,
        C=1.0
    ),

    "xgb.pkl": XGBClassifier(
        n_estimators=300,
        max_depth=5,
        learning_rate=0.05,
        subsample=0.90,
        colsample_bytree=0.90,
        eval_metric="logloss",
        random_state=42
    )
}

best_score = 0
best_model = ""

print("\nMODEL RESULTS")
print("=" * 70)

for file_name, model in models.items():

    # Train
    model.fit(X_train, y_train)

    # Predict
    pred = model.predict(X_test)

    # Metrics
    acc = accuracy_score(y_test, pred)
    pre = precision_score(y_test, pred, zero_division=0)
    rec = recall_score(y_test, pred, zero_division=0)
    f1 = f1_score(y_test, pred, zero_division=0)

    # Cross Validation
    cv = cross_val_score(model, X, y, cv=5).mean()

    print(f"\n{file_name}")
    print(f"Accuracy : {acc:.4f}")
    print(f"Precision: {pre:.4f}")
    print(f"Recall   : {rec:.4f}")
    print(f"F1 Score : {f1:.4f}")
    print(f"CV Score : {cv:.4f}")

    # Save model
    with open(file_name, "wb") as f:
        pickle.dump(model, f)

    # Best model by F1 score
    if f1 > best_score:
        best_score = f1
        best_model = file_name

print("\n" + "=" * 70)
print("BEST MODEL :", best_model)
print("BEST F1 SCORE :", round(best_score, 4))
print("=" * 70)
