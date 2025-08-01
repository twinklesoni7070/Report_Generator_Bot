def evaluate_performance(data):
    strengths = []
    improvements = []

    for subject, score in data["scores"].items():
        if score >= 80:
            strengths.append(subject)
        elif score <= 60:
            improvements.append(subject)

    for skill, rating in data["survey"].items():
        if rating >= 4:
            strengths.append(skill)
        elif rating <= 2:
            improvements.append(skill)

    return {
        "strengths": strengths,
        "improvements": improvements
    }
