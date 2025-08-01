from chatbot.bot import get_student_input
from logic.evaluator import evaluate_performance
from logic.report_generator import generate_report
import os

def main():
    student_data = get_student_input()
    evaluation = evaluate_performance(student_data)
    report = generate_report(student_data, evaluation)

    print("\nGenerated Report:\n")
    print(report)

    file_name = f"{student_data['id']}_report.txt"
    file_path = os.path.join("reports", file_name)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(report)
    print(f"\nReport saved to: {file_path}")

if __name__ == "__main__":
    main()
