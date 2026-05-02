# # # # ===========================
# # # # app.py
# # # # Run: streamlit run app.py
# # # # ===========================

# # # import streamlit as st

# # # from my_model import load_best_model, predict_student
# # # from explain import explain_prediction
# # # from prevention import recommend_actions
# # # from compare_models import model_scores_chart
# # # from tracking import tracking_chart
# # # from utils import risk_label, retention_message

# # # # ------------------------------------------------
# # # # PAGE CONFIG
# # # # ------------------------------------------------
# # # st.set_page_config(
# # #     page_title="EduShield AI",
# # #     page_icon="🎓",
# # #     layout="wide"
# # # )

# # # # ------------------------------------------------
# # # # TITLE
# # # # ------------------------------------------------
# # # st.title("🎓 EduShield AI")
# # # st.subheader("Student Dropout Prevention Engine")

# # # # ------------------------------------------------
# # # # SIDEBAR
# # # # ------------------------------------------------
# # # menu = st.sidebar.selectbox(
# # #     "Navigation",
# # #     [
# # #         "Home",
# # #         "Predict Student Risk",
# # #         "Compare Models",
# # #         "Recovery Tracking"
# # #     ]
# # # )

# # # # ------------------------------------------------
# # # # HOME
# # # # ------------------------------------------------
# # # if menu == "Home":

# # #     st.markdown("""
# # #     ## 🚀 Workflow

# # #     **Predict → Explain → Prevent → Track**
# # #     """)

# # #     c1, c2, c3 = st.columns(3)

# # #     c1.metric("Students", "649")
# # #     c2.metric("Dropout Cases", "100")
# # #     c3.metric("Best Model", "XGBoost")

# # #     st.info("""
# # #     We selected XGBoost using F1-score and Recall,
# # #     not only accuracy.
# # #     """)

# # # # ------------------------------------------------
# # # # PREDICT
# # # # ------------------------------------------------
# # # elif menu == "Predict Student Risk":

# # #     st.subheader("🎯 Live Prediction")

# # #     model = load_best_model()

# # #     col1, col2 = st.columns(2)

# # #     with col1:
# # #         age = st.slider("Age", 14, 25, 17)
# # #         study = st.slider("Study Time", 1, 4, 2)
# # #         failures = st.slider("Number of Failures", 0, 4, 0)
# # #         absences = st.slider("Absences", 0, 50, 5)

# # #     with col2:
# # #         g1 = st.slider("Grade 1", 0, 20, 10)
# # #         g2 = st.slider("Grade 2", 0, 20, 10)
# # #         final = st.slider("Final Grade", 0, 20, 10)
# # #         internet = st.selectbox("Internet Access", [0, 1])

# # #     if st.button("Predict Risk"):

# # #         score = predict_student(
# # #             model,
# # #             age,
# # #             study,
# # #             failures,
# # #             absences,
# # #             g1,
# # #             g2,
# # #             final,
# # #             internet
# # #         )

# # #         st.metric("Dropout Risk %", score)
# # #         st.success(risk_label(score))
# # #         st.warning(retention_message(score))

# # #         # Reasons
# # #         st.markdown("### 🔍 Why At Risk?")
# # #         reasons = explain_prediction(
# # #             age, study, failures, absences, g1, g2, final, internet
# # #         )

# # #         for r in reasons:
# # #             st.write("•", r)

# # #         # Prevention
# # #         st.markdown("### 🛡 Prevention Actions")
# # #         actions = recommend_actions(
# # #             age, study, failures, absences, g1, g2, final, internet
# # #         )

# # #         for a in actions:
# # #             st.write("✅", a)

# # # # ------------------------------------------------
# # # # MODEL COMPARISON
# # # # ------------------------------------------------
# # # elif menu == "Compare Models":
# # #     model_scores_chart()

# # # # ------------------------------------------------
# # # # TRACKING
# # # # ------------------------------------------------
# # # elif menu == "Recovery Tracking":
# # #     tracking_chart()
# # # ===========================
# # # app.py (FINAL PREMIUM VERSION)
# # # Run: python -m streamlit run app.py
# # # ===========================

# # import streamlit as st
# # from my_model import load_best_model, predict_student
# # from explain import explain_prediction
# # import os
# # os.environ["STREAMLIT_DISABLE_ARROW"] = "1"

# # import streamlit as st
# # from prevention import recommend_actions
# # from visuals import (
# #     risk_gauge,
# #     model_wise_accuracy,
# #     feature_importance,
# #     recovery_chart,
# #     class_balance
# # )
# # from utils import risk_label, retention_message

# # # -------------------------------------------------
# # # PAGE CONFIG
# # # -------------------------------------------------
# # st.set_page_config(
# #     page_title="EduShield AI",
# #     page_icon="🎓",
# #     layout="wide"
# # )

# # # -------------------------------------------------
# # # PREMIUM DARK THEME
# # # -------------------------------------------------
# # st.markdown("""
# # <style>
# # .stApp {
# #     background: linear-gradient(135deg,#0f172a,#111827,#1e1b4b);
# #     color: white;
# # }

# # section[data-testid="stSidebar"] {
# #     background: #111827;
# # }

# # div[data-testid="metric-container"] {
# #     background: rgba(255,255,255,0.06);
# #     border: 1px solid rgba(255,255,255,0.08);
# #     padding: 18px;
# #     border-radius: 16px;
# # }

# # h1, h2, h3, h4, p, label {
# #     color: white !important;
# # }

# # .stButton>button {
# #     background: #2563eb;
# #     color: white;
# #     border-radius: 10px;
# #     padding: 10px 18px;
# #     border: none;
# #     font-weight: bold;
# # }

# # .stButton>button:hover {
# #     background: #1d4ed8;
# # }
# # </style>
# # """, unsafe_allow_html=True)

# # # -------------------------------------------------
# # # HEADER
# # # -------------------------------------------------
# # st.title("🎓 EduShield AI")
# # st.caption("Predict → Explain → Prevent → Track")

# # # -------------------------------------------------
# # # SIDEBAR
# # # -------------------------------------------------
# # menu = st.sidebar.radio(
# #     "Navigation",
# #     [
# #         "🏠 Home",
# #         "🎯 Predict Risk",
# #         "📊 Model Analytics",
# #         "📈 Recovery Tracking"
# #     ]
# # )

# # # -------------------------------------------------
# # # HOME PAGE
# # # -------------------------------------------------
# # if menu == "🏠 Home":

# #     st.subheader("Dashboard Overview")

# #     c1, c2, c3 = st.columns(3)

# #     c1.metric("Students", "649")
# #     c2.metric("Dropout Cases", "100")
# #     c3.metric("Best Model", "XGBoost")

# #     st.markdown("---")

# #     col1, col2 = st.columns(2)

# #     with col1:
# #         class_balance()

# #     with col2:
# #         feature_importance()

# # # -------------------------------------------------
# # # PREDICTION PAGE
# # # -------------------------------------------------
# # elif menu == "🎯 Predict Risk":

# #     st.subheader("Live Student Dropout Prediction")

# #     model = load_best_model()

# #     col1, col2 = st.columns(2)

# #     with col1:
# #         age = st.slider("Age", 14, 25, 17)
# #         study = st.slider("Study Time", 1, 4, 2)
# #         failures = st.slider("Number of Failures", 0, 4, 0)
# #         absences = st.slider("Absences", 0, 50, 5)

# #     with col2:
# #         g1 = st.slider("Grade 1", 0, 20, 10)
# #         g2 = st.slider("Grade 2", 0, 20, 10)
# #         final = st.slider("Final Grade", 0, 20, 10)
# #         internet = st.selectbox("Internet Access", [0, 1])

# #     if st.button("Predict Now"):

# #         score = predict_student(
# #             model,
# #             age,
# #             study,
# #             failures,
# #             absences,
# #             g1,
# #             g2,
# #             final,
# #             internet
# #         )

# #         risk_gauge(score)

# #         st.success(risk_label(score))
# #         st.warning(retention_message(score))

# #         st.markdown("### 🔍 Why Student is At Risk")

# #         reasons = explain_prediction(
# #             age, study, failures, absences, g1, g2, final, internet
# #         )

# #         for r in reasons:
# #             st.write("•", r)

# #         st.markdown("### 🛡 Recommended Actions")

# #         actions = recommend_actions(
# #             age, study, failures, absences, g1, g2, final, internet
# #         )

# #         for a in actions:
# #             st.write("✅", a)

# # # -------------------------------------------------
# # # MODEL ANALYTICS PAGE
# # # -------------------------------------------------
# # elif menu == "📊 Model Analytics":

# #     st.subheader("AI Model Performance Dashboard")
# #     model_wise_accuracy()

# # # -------------------------------------------------
# # # RECOVERY TRACKING PAGE
# # # -------------------------------------------------
# # elif menu == "📈 Recovery Tracking":

# #     st.subheader("Student Recovery Progress")
# #     recovery_chart()
# # ===========================
# # app.py (FINAL CLEAN VERSION)
# # Run: streamlit run app.py
# # ===========================

# import os
# os.environ["STREAMLIT_DISABLE_ARROW"] = "1"

# import streamlit as st
# from my_model import load_best_model, predict_student
# from explain import explain_prediction
# from prevention import recommend_actions
# from visuals import (
#     risk_gauge,
#     model_wise_accuracy,
#     feature_importance,
#     recovery_chart,
#     class_balance
# )
# from utils import risk_label, retention_message

# # -------------------------------------------------
# # PAGE CONFIG
# # -------------------------------------------------
# st.set_page_config(
#     page_title="EduShield AI",
#     page_icon="E",
#     layout="wide"
# )

# # -------------------------------------------------
# # DARK CLEAN UI
# # -------------------------------------------------
# st.markdown("""
# <style>
# .stApp {
#     background: linear-gradient(135deg,#0f172a,#111827,#1e1b4b);
#     color: white;
# }
# section[data-testid="stSidebar"] {
#     background: #111827;
# }
# div[data-testid="metric-container"] {
#     background: rgba(255,255,255,0.06);
#     border: 1px solid rgba(255,255,255,0.08);
#     padding: 18px;
#     border-radius: 16px;
# }
# h1,h2,h3,h4,p,label,span {
#     color: white !important;
# }
# .stButton>button {
#     background: #2563eb;
#     color: white;
#     border-radius: 10px;
#     padding: 10px 18px;
#     border: none;
#     font-weight: bold;
# }
# .stButton>button:hover {
#     background: #1d4ed8;
# }
# </style>
# """, unsafe_allow_html=True)

# # -------------------------------------------------
# # HEADER
# # -------------------------------------------------
# st.title("EduShield AI")
# st.caption("Predict → Explain → Prevent → Track")

# # -------------------------------------------------
# # SIDEBAR DROPDOWN
# # -------------------------------------------------
# st.sidebar.markdown("## Menu")

# menu = st.sidebar.selectbox(
#     "Navigation",
#     [
#         "Home",
#         "Predict Risk",
#         "Model Analytics",
#         "Recovery Tracking"
#     ]
# )

# # -------------------------------------------------
# # HOME
# # -------------------------------------------------
# if menu == "Home":

#     st.subheader("Dashboard Overview")

#     c1, c2, c3 = st.columns(3)

#     c1.metric("Students", "649")
#     c2.metric("Dropout Cases", "100")
#     c3.metric("Best Model", "XGBoost")

#     st.markdown("---")

#     col1, col2 = st.columns(2)

#     with col1:
#         class_balance()

#     with col2:
#         feature_importance()

# # -------------------------------------------------
# # PREDICTION
# # -------------------------------------------------
# elif menu == "Predict Risk":

#     st.subheader("Live Student Prediction")

#     model = load_best_model()

#     col1, col2 = st.columns(2)

#     with col1:
#         age = st.slider("Age", 14, 25, 17)
#         study = st.slider("Study Time", 1, 4, 2)
#         failures = st.slider("Number of Failures", 0, 4, 0)
#         absences = st.slider("Absences", 0, 50, 5)

#     with col2:
#         g1 = st.slider("Grade 1", 0, 20, 10)
#         g2 = st.slider("Grade 2", 0, 20, 10)
#         final = st.slider("Final Grade", 0, 20, 10)
#         internet = st.selectbox("Internet Access", [0, 1])

#     if st.button("Predict Now"):

#         score = predict_student(
#             model,
#             age,
#             study,
#             failures,
#             absences,
#             g1,
#             g2,
#             final,
#             internet
#         )

#         risk_gauge(score)

#         st.success(risk_label(score))
#         st.warning(retention_message(score))

#         st.markdown("### Reasons")

#         reasons = explain_prediction(
#             age, study, failures, absences, g1, g2, final, internet
#         )

#         for r in reasons:
#             st.write("-", r)

#         st.markdown("### Recommended Actions")

#         actions = recommend_actions(
#             age, study, failures, absences, g1, g2, final, internet
#         )

#         for a in actions:
#             st.write("-", a)

# # -------------------------------------------------
# # MODEL ANALYTICS
# # -------------------------------------------------
# elif menu == "Model Analytics":

#     st.subheader("Model Performance")
#     model_wise_accuracy()

# # -------------------------------------------------
# # TRACKING
# # -------------------------------------------------
# elif menu == "Recovery Tracking":

#     st.subheader("Recovery Progress")
#     recovery_chart()
# ===========================
# UPDATED app.py
# Added: Why Our Model Wins
# Clean Final Version
# Run: streamlit run app.py
# ===========================

import os
os.environ["STREAMLIT_DISABLE_ARROW"] = "1"

import streamlit as st
from my_model import load_best_model, predict_student
from explain import explain_prediction
from prevention import recommend_actions
from visuals import (
    risk_gauge,
    model_wise_accuracy,
    feature_importance,
    recovery_chart,
    class_balance,
    why_my_model_is_best
)
from utils import risk_label, retention_message

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="EduShield AI",
    page_icon="E",
    layout="wide"
)

# -------------------------------------------------
# CLEAN DARK UI
# -------------------------------------------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg,#0f172a,#111827,#1e1b4b);
    color: white;
}
section[data-testid="stSidebar"] {
    background: #111827;
}
div[data-testid="metric-container"] {
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.08);
    padding: 18px;
    border-radius: 16px;
}
h1,h2,h3,h4,p,label,span {
    color: white !important;
}
.stButton>button {
    background: #2563eb;
    color: white;
    border-radius: 10px;
    padding: 10px 18px;
    border: none;
    font-weight: bold;
}
.stButton>button:hover {
    background: #1d4ed8;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# HEADER
# -------------------------------------------------
st.title("EduShield AI")
st.caption("Predict → Explain → Prevent → Track")

# -------------------------------------------------
# SIDEBAR
# -------------------------------------------------
st.sidebar.markdown("## Menu")

menu = st.sidebar.selectbox(
    "Navigation",
    [
        "Home",
        "Predict Risk",
        "Model Analytics",
        "Why Our Model Wins",
        "Recovery Tracking"
    ]
)

# -------------------------------------------------
# HOME
# -------------------------------------------------
if menu == "Home":

    st.subheader("Dashboard Overview")

    c1, c2, c3 = st.columns(3)

    c1.metric("Students", "649")
    c2.metric("Dropout Cases", "100")
    c3.metric("Best Model", "XGBoost")

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        class_balance()

    with col2:
        feature_importance()

# -------------------------------------------------
# PREDICT RISK
# -------------------------------------------------
elif menu == "Predict Risk":

    st.subheader("Live Student Prediction")

    model = load_best_model()

    col1, col2 = st.columns(2)

    with col1:
        age = st.slider("Age", 14, 25, 17)
        study = st.slider("Study Time", 1, 4, 2)
        failures = st.slider("Number of Failures", 0, 4, 0)
        absences = st.slider("Absences", 0, 50, 5)

    with col2:
        g1 = st.slider("Grade 1", 0, 20, 10)
        g2 = st.slider("Grade 2", 0, 20, 10)
        final = st.slider("Final Grade", 0, 20, 10)
        internet = st.selectbox("Internet Access", [0, 1])

    if st.button("Predict Now"):

        score = predict_student(
            model,
            age,
            study,
            failures,
            absences,
            g1,
            g2,
            final,
            internet
        )

        risk_gauge(score)

        st.success(risk_label(score))
        st.warning(retention_message(score))

        st.markdown("### Reasons")

        reasons = explain_prediction(
            age, study, failures, absences, g1, g2, final, internet
        )

        for r in reasons:
            st.write("-", r)

        st.markdown("### Recommended Actions")

        actions = recommend_actions(
            age, study, failures, absences, g1, g2, final, internet
        )

        for a in actions:
            st.write("-", a)

# -------------------------------------------------
# MODEL ANALYTICS
# -------------------------------------------------
elif menu == "Model Analytics":

    st.subheader("Model Performance")
    model_wise_accuracy()

# -------------------------------------------------
# WHY OUR MODEL WINS
# -------------------------------------------------
elif menu == "Why Our Model Wins":

    why_my_model_is_best()

# -------------------------------------------------
# RECOVERY TRACKING
# -------------------------------------------------
elif menu == "Recovery Tracking":

    st.subheader("Recovery Progress")
    recovery_chart()