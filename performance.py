from memory import load_memory

def analyze_performance():
    data = load_memory()
    scores = data["scores"]

    if not scores:
        return "No performance data available."

    weak_subjects = []

    for entry in scores:
        if entry["score"] < 60:
            weak_subjects.append(entry["subject"])

    if weak_subjects:
        return f"Weak subjects detected: {set(weak_subjects)}. Increase study time."
    else:
        return "Good performance overall. Maintain consistency!"
