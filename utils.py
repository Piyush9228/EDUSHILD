# ===========================
# utils.py
# Helper utility functions
# ===========================

def risk_label(score):
    """
    Convert numeric risk score into label
    """

    if score >= 75:
        return "🔴 High Risk"

    elif score >= 40:
        return "🟠 Medium Risk"

    else:
        return "🟢 Low Risk"


def pass_fail_label(final_grade):
    """
    Grade based status
    """

    if final_grade >= 10:
        return "Pass"

    return "Fail"


def retention_message(score):
    """
    Motivational retention message
    """

    if score >= 75:
        return "Immediate intervention required."

    elif score >= 40:
        return "Monitor closely and provide support."

    return "Student progressing well."


def percentage(value):
    """
    Convert decimal to %
    """

    return round(value * 100, 2)