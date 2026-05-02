# ===========================
# explain.py
# Explain why student is at risk
# ===========================

def explain_prediction(
    age,
    study,
    failures,
    absences,
    g1,
    g2,
    final,
    internet
):
    reasons = []

    # Academic reasons
    if study <= 1:
        reasons.append("Low study time")

    if failures >= 2:
        reasons.append("Multiple previous failures")

    if g1 < 10:
        reasons.append("Low Grade 1 performance")

    if g2 < 10:
        reasons.append("Low Grade 2 performance")

    if final < 10:
        reasons.append("Low final grade")

    # Attendance
    if absences >= 10:
        reasons.append("High number of absences")

    # Access issue
    if internet == 0:
        reasons.append("No internet access")

    # Age factor
    if age >= 20:
        reasons.append("Over-age academic progression risk")

    # If no strong reasons
    if len(reasons) == 0:
        reasons.append("No major risk factors detected")

    return reasons