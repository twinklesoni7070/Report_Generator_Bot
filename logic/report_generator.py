def generate_report(student, evaluation):
    report = f"Student Report\n"
    report += f"Name: {student['name']}\n"
    report += f"ID: {student['id']}\n\n"

    report += "Scores:\n"
    for subject, score in student["scores"].items():
        report += f"  {subject}: {score}\n"

    report += "\nSurvey Ratings (1-5):\n"
    for skill, rating in student["survey"].items():
        report += f"  {skill}: {rating}\n"

    report += "\nStrengths:\n"
    if evaluation["strengths"]:
        for item in evaluation["strengths"]:
            report += f"  - {item}\n"
    else:
        report += "  None\n"

    report += "\nAreas for Improvement:\n"
    if evaluation["improvements"]:
        for item in evaluation["improvements"]:
            report += f"  - {item}\n"
    else:
        report += "  None\n"

    return report
