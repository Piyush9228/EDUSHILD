# ===========================
# my_model.py
# Final Version using XGBoost
# ===========================

import pickle
import pandas as pd

# Final best model selected
BEST_MODEL_FILE = "xgb.pkl"


def load_best_model():
    """
    Load saved best trained model
    """
    with open(BEST_MODEL_FILE, "rb") as f:
        model = pickle.load(f)

    return model


def predict_student(
    model,
    age,
    study,
    failures,
    absences,
    g1,
    g2,
    final,
    internet
):
    """
    Predict dropout risk %
    Must match train_models.py features
    """

    data = {
        "Gender": 0,
        "Age": age,
        "Address": 1,
        "Family_Size": 1,
        "Parental_Status": 1,
        "Mother_Education": 2,
        "Father_Education": 2,
        "Travel_Time": 1,
        "Study_Time": study,
        "Number_of_Failures": failures,
        "School_Support": 0,
        "Family_Support": 1,
        "Extra_Paid_Class": 0,
        "Extra_Curricular_Activities": 1,
        "Attended_Nursery": 1,
        "Wants_Higher_Education": 1,
        "Internet_Access": internet,
        "In_Relationship": 0,
        "Family_Relationship": 4,
        "Free_Time": 3,
        "Going_Out": 3,
        "Weekend_Alcohol_Consumption": 1,
        "Weekday_Alcohol_Consumption": 1,
        "Health_Status": 4,
        "Number_of_Absences": absences,
        "Grade_1": g1,

        # Engineered features
        "Risk_Behaviour_Score": failures + absences + 2,

        # One-hot encoded columns
        "Mother_Job_health": 0,
        "Mother_Job_other": 1,
        "Mother_Job_services": 0,
        "Mother_Job_teacher": 0,

        "Father_Job_health": 0,
        "Father_Job_other": 1,
        "Father_Job_services": 0,
        "Father_Job_teacher": 0
    }

    # Create dataframe
    input_df = pd.DataFrame([data])

    # Ensure same feature order used in training
    training_features = model.get_booster().feature_names

    for col in training_features:
        if col not in input_df.columns:
            input_df[col] = 0

    input_df = input_df[training_features]

    # Predict probability
    risk_prob = model.predict_proba(input_df)[0][1]

    return round(risk_prob * 100, 2)