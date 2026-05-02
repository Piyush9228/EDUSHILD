# ===========================
# compare_models.py
# Show model comparison chart
# ===========================

import streamlit as st
import pandas as pd
import plotly.express as px


def model_scores_chart():

    # Example scores (replace with real results if needed)
    data = {
        "Model": [
            "Logistic Regression",
            "Decision Tree",
            "Random Forest",
            "Gradient Boosting",
            "SVM",
            "EduShield AI (XGBoost)"
        ],
        "Accuracy": [
            0.84,
            0.86,
            0.91,
            0.90,
            0.88,
            0.94
        ]
    }

    df = pd.DataFrame(data)

    st.subheader("📊 Model Accuracy Comparison")

    fig = px.bar(
        df,
        x="Model",
        y="Accuracy",
        text="Accuracy",
        title="Best Model Selection"
    )

    fig.update_traces(texttemplate='%{text:.2f}', textposition='outside')
    fig.update_layout(yaxis_range=[0,1])

    st.plotly_chart(fig, use_container_width=True)

    st.success(
        "EduShield AI (XGBoost) selected as final model due to highest accuracy."
    )