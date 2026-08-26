# Student Grade Calculator - Advanced Challenge
# Python Programming Internship - Task 1

def get_mark(subject):
    while True:
        try:
            mark = float(input(f"Enter marks for {subject} (0-100): "))
            if 0 <= mark <= 100:
                return mark
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


def get_grade(percentage):
    if percentage >= 90:
        return "A"
    if percentage >= 75:
        return "B"
    if percentage >= 60:
        return "C"
    if percentage >= 40:
        return "D"
    return "F"


def main():
    try:
        count = int(input("Enter number of subjects: "))
        if count <= 0:
            print("Number of subjects must be greater than 0.")
            return
    except ValueError:
        print("Please enter a valid whole number.")
        return

    marks = {}
    for index in range(1, count + 1):
        subject = input(f"Enter subject {index} name: ").strip()
        while not subject:
            print("Subject name cannot be empty.")
            subject = input(f"Enter subject {index} name: ").strip()
        marks[subject] = get_mark(subject)

    total = sum(marks.values())
    percentage = total / count
    grade = get_grade(percentage)

    report_lines = [
        "Student Grade Calculator Report",
        "=" * 40,
    ]
    for subject, mark in marks.items():
        report_lines.append(f"{subject}: {mark:.2f}")
    report_lines.extend([
        "-" * 40,
        f"Total Marks: {total:.2f}",
        f"Percentage: {percentage:.2f}%",
        f"Grade: {grade}",
    ])

    report = "\n".join(report_lines)
    print("\n" + report)

    with open("grade_report.txt", "w", encoding="utf-8") as file:
        file.write(report + "\n")

    print("\nReport saved to grade_report.txt.")


if __name__ == "__main__":
    main()
