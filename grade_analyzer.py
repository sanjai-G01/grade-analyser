PASS_MARK = 40


def get_grade(average):
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def analyze_student(name, marks):
    student_name = name.strip()
    if not student_name:
        raise ValueError("Student name cannot be empty.")
    if not marks:
        raise ValueError("A student must have marks for at least one subject.")

    for subject, mark in marks.items():
        if not 0 <= mark <= 100:
            raise ValueError(f"{subject} mark must be between 0 and 100.")

    total = sum(marks.values())
    average = total / len(marks)
    passed = all(mark >= PASS_MARK for mark in marks.values())

    return {
        "name": student_name,
        "marks": marks,
        "total": total,
        "average": average,
        "grade": get_grade(average) if passed else "F",
        "status": "PASS" if passed else "FAIL",
    }


def prompt_positive_integer(message):
    while True:
        try:
            value = int(input(message))
        except ValueError:
            print("Enter a whole number greater than zero.")
            continue

        if value > 0:
            return value
        print("Enter a whole number greater than zero.")


def prompt_non_empty_text(message):
    while True:
        value = input(message).strip()
        if value:
            return value
        print("This field cannot be empty.")


def prompt_mark(student_name, subject):
    while True:
        try:
            mark = float(input(f"  {subject} mark for {student_name} (0-100): "))
        except ValueError:
            print("  Enter a number between 0 and 100.")
            continue

        if 0 <= mark <= 100:
            return mark
        print("  Enter a number between 0 and 100.")


def print_report(results):
    print("\n" + "=" * 58)
    print("STUDENT GRADE REPORT")
    print("=" * 58)

    for result in results:
        marks_summary = ", ".join(
            f"{subject}: {mark:g}" for subject, mark in result["marks"].items()
        )
        print(f"\n{result['name']}")
        print(f"  Marks: {marks_summary}")
        print(f"  Total: {result['total']:g}")
        print(f"  Average: {result['average']:.2f}")
        print(f"  Grade: {result['grade']} | Status: {result['status']}")

    class_average = sum(result["average"] for result in results) / len(results)
    top_student = max(results, key=lambda result: result["average"])
    print("\n" + "-" * 58)
    print(f"Class average: {class_average:.2f}")
    print(f"Highest average: {top_student['name']} ({top_student['average']:.2f})")
    print("=" * 58)


def main():
    print("Student Grade Analyzer")
    print("Enter marks from 0 to 100. A mark below 40 is a fail.\n")

    student_count = prompt_positive_integer("Number of students: ")
    subject_count = prompt_positive_integer("Number of subjects: ")

    subjects = []
    while len(subjects) < subject_count:
        subject = prompt_non_empty_text(f"Subject {len(subjects) + 1} name: ")
        if any(subject.casefold() == existing.casefold() for existing in subjects):
            print("That subject has already been added.")
            continue
        subjects.append(subject)

    results = []
    for student_number in range(1, student_count + 1):
        print(f"\nStudent {student_number}")
        name = prompt_non_empty_text("Student name: ")
        marks = {subject: prompt_mark(name, subject) for subject in subjects}
        results.append(analyze_student(name, marks))

    print_report(results)


if __name__ == "__main__":
    main()