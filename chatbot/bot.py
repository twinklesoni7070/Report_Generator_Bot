def get_student_input():
    print("Enter student details:")
    name = input("Name: ")
    student_id = input("ID: ")
    math = int(input("Math score (0-100): "))
    science = int(input("Science score (0-100): "))
    english = int(input("English score (0-100): "))
    participation = int(input("Participation (1-5): "))
    confidence = int(input("Confidence (1-5): "))
    homework = int(input("Homework completion (1-5): "))
    teamwork = int(input("Teamwork (1-5): "))

    return {
        "name": name,
        "id": student_id,
        "scores": {
            "Math": math,
            "Science": science,
            "English": english
        },
        "survey": {
            "Participation": participation,
            "Confidence": confidence,
            "Homework": homework,
            "Teamwork": teamwork
        }
    }
