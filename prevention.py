# ===========================
# prevention.py
# Smart intervention engine
# ===========================

def recommend_actions(
    age,
    study,
    failures,
    absences,
    g1,
    g2,
    final,
    internet
):
    actions = []

    # Academic help
    if study <= 1 or g1 < 10 or g2 < 10 or final < 10:
        actions.append("Assign academic mentor")
        actions.append("Generate personalized study plan")

    # Failure recovery
    if failures >= 2:
        actions.append("Provide remedial coaching sessions")

    # Attendance support
    if absences >= 10:
        actions.append("Send attendance alert to mentor/parent")
        actions.append("Schedule counseling for attendance improvement")

    # Digital support
    if internet == 0:
        actions.append("Provide offline study resources / lab access")

    # Age / progression support
    if age >= 20:
        actions.append("Career guidance and re-engagement counseling")

    # Safe student
    if len(actions) == 0:
        actions.append("Continue regular monitoring")

    return actions