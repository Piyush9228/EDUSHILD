# ===========================
# tracking.py
# Weekly recovery / risk trend
# ===========================

import streamlit as st
import pandas as pd
import plotly.express as px


def tracking_chart():

    st.subheader("📈 Student Recovery Tracking")

    # Demo recovery data after interventions
    df = pd.DataFrame({
        "Week": [1, 2, 3, 4, 5, 6],
        "Risk_Score": [91, 78, 64, 49, 32, 18]
    })

    fig = px.line(
        df,
        x="Week",
        y="Risk_Score",
        markers=True,
        title="Dropout Risk Reduction Over Time"
    )

    fig.update_layout(yaxis_range=[0, 100])

    st.plotly_chart(fig, use_container_width=True)

    st.success(
        "Risk reduced after mentor support, study plan, and counseling."
    )