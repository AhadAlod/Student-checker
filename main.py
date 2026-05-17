from grading import is_valid_score,classify_score,give_advice
from report_writer import build_report,save_report
from file_manager import organize_report 

try:
    student_name = input("Enter student name: ").strip()  

    if student_name == "":
        print("Student name cannot be empty.")
    else:
        score = float(input("Enter student score from 0 to 100: "))

        if not is_valid_score(score):
            print("Score must be between 0 and 100.")
        else:
            status = classify_score(score)
            report = build_report(student_name, score, status)
            filename = save_report(student_name, report)


            # NEW: organize report into folders by status
            result = organize_report(filename, status)
            print(result)

            print(report)
            print("Advice:", give_advice(score))
            print(f"Report saved to: {filename}")

except ValueError:
    print("Invalid input. Score must be a number.")