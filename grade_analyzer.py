# grade_analyzer.py

# -------------------------------
# Task 1 — Process the Scores
# -------------------------------
def process_scores(students):
    averages = {}

    for name, scores in students.items():
        if len(scores) > 0:
            avg = round(sum(scores) / len(scores), 2)
        else:
            avg = 0.0
        averages[name] = avg

    return averages


# -------------------------------
# Task 2 — Classify the Grades
# -------------------------------
def classify_grades(averages):
    classified = {}

    # Grading thresholds (local variables)
    A_THRESHOLD = 90
    B_THRESHOLD = 75
    C_THRESHOLD = 60

    for name, avg in averages.items():
        if avg >= A_THRESHOLD:
            grade = "A"
        elif avg >= B_THRESHOLD:
            grade = "B"
        elif avg >= C_THRESHOLD:
            grade = "C"
        else:
            grade = "F"

        classified[name] = (avg, grade)

    return classified


# -------------------------------
# Task 3 — Generate the Report
# -------------------------------
def generate_report(classified, passing_avg=70):
    print("===== Student Grade Report =====")

    total_students = len(classified)
    passed = 0

    for name, (avg, grade) in classified.items():
        status = "PASS" if avg >= passing_avg else "FAIL"
        if status == "PASS":
            passed += 1

        print(f"{name:<10} | Avg: {avg:<6} | Grade: {grade} | Status: {status}")

    failed = total_students - passed

    print("================================")
    print(f"Total Students : {total_students}")
    print(f"Passed         : {passed}")
    print(f"Failed         : {failed}")

    return passed


# -------------------------------
# Main Block
# -------------------------------
if __name__ == "__main__":
    students = {
        "Alice": [85, 90, 88, 82],
        "Bob": [60, 65, 63, 62],
        "Clara": [95, 98, 94, 98]
    }

    averages = process_scores(students)
    classified = classify_grades(averages)
    generate_report(classified)