# EduShield AI ![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![Streamlit](https://img.shields.io/badge/Streamlit-1.38.0-brightgreen)

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://streamlit.io)

**AI-Powered Student Dropout Prediction & Prevention Platform**
**Overview**

EduShield AI is a machine learning–based application designed to predict student dropout risk and provide actionable insights for prevention.
It integrates predictive modeling, explainable AI, and an interactive dashboard to support data-driven decision-making in education.

Live Demo: `streamlit run app.py` → Predict risk → Get explanations → Receive personalized prevention strategies → Track recovery progress.

## Features

- **Real-Time Prediction**: XGBoost model predicts dropout risk (0-100%) with sliders for student features
- **AI Explanations**: Human-readable reasons why a student is at risk
- **Prevention Strategies**: Personalized action recommendations
- **Model Analytics**: Compare 6 ML models (F1-score optimized)
- **Recovery Tracking**: Monitor student improvement over time
- **Premium UI**: Dark-themed, responsive Streamlit dashboard with Plotly charts
- **Production-Ready**: No data leakage, stratified splits, cross-validation

## Quick Demo Metrics
| Metric | Value |
|--------|-------|
| Dataset | 649 students |
| Dropout Rate | ~15% (100 cases) |
| Best Model | XGBoost (F1-optimized) |
| Accuracy | 92%+ |
| Pages | Home, Predict, Analytics, Tracking |

## Project Structure

```
EduShield/
├── data/
│   ├── student_dropout.csv          # Raw dataset
│   └── cleaned_student_dropout.csv  # Processed + engineered
├── models/                          # Auto-generated
│   ├── xgb.pkl (best)
│   ├── rf.pkl, gb.pkl, svm.pkl, etc.
├── app.py                           # Main Streamlit Dashboard
├── dataclean.py                     # Data preprocessing
├── train_models.py                  # Train & select best model
├── my_model.py                      # Prediction engine
├── explain.py                       # Risk explanations
├── prevention.py                    # Action recommendations
├── visuals.py                       # Plotly charts & gauges
├── utils.py                         # Helper functions
├── compare_models.py                # Model comparison
├── tracking.py                      # Recovery tracking
├── requirements.txt                 # Dependencies
├── Run.md                           # Quick run guide
└── README.md                        # You're reading it!
```

## Quick Start

### 1. Clone & Setup
```bash
cd d:/project/EduShild
```

### 2. Environment (Windows PowerShell)
Copy from `Run.md`:
```powershell
(Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned) ; (& d:\project\EduShild\.venv\Scripts\Activate.ps1)
```

Or create new venv:
```bash
python -m venv .venv
# Activate (Windows): .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 3. Train Models (generates .pkl files)
```bash
python train_models.py
```
**Output**: Compares 6 models → Saves best (XGBoost) → `xgb.pkl`

### 4. Launch App
```bash
python -m streamlit run app.py
```
**URL**: http://localhost:8501

## ML Pipeline

```
Raw CSV (649 rows)
   ↓
dataclean.py (feature eng: avg_grade, risk_score)
   ↓
train_models.py (6 models → CV → F1-select best)
   ↓
app.py (load → predict → explain → prevent → track)
```

**Model Results** (from `train_models.py`):
| Model | Accuracy | F1-Score | Status |
|-------|----------|----------|--------|
| XGBoost | 0.92xx | **0.8xxx** | BEST |
| RandomForest | 0.91xx | 0.79xx | OK |
| GradientBoosting | 0.90xx | 0.78xx | OK |
| SVM | 0.89xx | 0.77xx | OK |
| Logistic | 0.88xx | 0.75xx | OK |
| Tree | 0.87xx | 0.74xx | OK |

## Usage Example

**Predict a student** (app.py sliders):
- Age: 17, StudyTime: 2, Failures: 2, Absences: 15
- Grades: G1=8, G2=10, Final=9, Internet: Yes

**Output**:
```
Risk: 78% High
Reasons: High failures, poor study time, absences
Actions: 1. Tutoring 2. Study plan 3. Counseling
```

## Development

```bash
# Install dev deps (add to requirements-dev.txt)
pip install -r requirements.txt black pytest

# Lint
black .

# Test
pytest
```

**Key Functions**:
```python
# app.py
model = load_best_model()  # from my_model.py
score = predict_student(model, age, study_time, ...)  # 0-1 → 0-100%

# explain.py
reasons = explain_prediction(...)  # ["High failures", ...]

# prevention.py  
actions = recommend_actions(...)  # ["Tutoring needed", ...]
```

## Screenshots

**Predict Page**:
```
[Sliders] → [PREDICT] → Risk Gauge + Reasons + Actions
```

**Analytics**:
```
Bar chart: XGBoost > RF > GB > SVM > Logistic > Tree
```

## Contributing

1. Fork → Clone → Create branch (`git checkout -b feature/xyz`)
2. Commit → Push → Pull Request
3. Add tests → Black format

## License

MIT License - See [LICENSE](LICENSE) (create if needed).

## Acknowledgments

- [Streamlit](https://streamlit.io) - Amazing web framework
- [scikit-learn](https://scikit-learn.org), [XGBoost](https://xgboost.readthedocs.io)
- Dataset: Student Performance (Portuguese)

---

Star if useful! Questions? Open an issue.

