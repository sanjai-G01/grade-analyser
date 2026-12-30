import math

from grading_config import GRADING_SCALE, PASSING_PERCENTAGE


def _is_number(value):
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        return False
    try:
        return math.isfinite(value)
    except OverflowError:
        return False


def validate_grading_configuration(
    grading_scale=GRADING_SCALE,
    passing_percentage=PASSING_PERCENTAGE,
):
    if not _is_number(passing_percentage) or not 0 <= passing_percentage <= 100:
        raise ValueError("Passing percentage must be between 0 and 100.")
    if not isinstance(grading_scale, (list, tuple)) or not grading_scale:
        raise ValueError("Add at least one grade band to the grading scale.")

    bands = []
    seen_minimums = set()
    seen_grades = set()
    for band in grading_scale:
        if not isinstance(band, (list, tuple)) or len(band) != 3:
            raise ValueError(
                "Each grade band must contain a minimum percentage, grade, "
                "and grade point."
            )
        minimum, grade, point = band
        if not _is_number(minimum) or not 0 <= minimum <= 100:
            raise ValueError("Grade boundaries must be between 0 and 100.")
        if not isinstance(grade, str) or not grade.strip():
            raise ValueError("Every grade band needs a grade label.")
        if not _is_number(point) or point < 0:
            raise ValueError("Grade points must be zero or greater.")
        if minimum in seen_minimums:
            raise ValueError("Grade boundaries must be unique.")
        if grade.casefold() in seen_grades:
            raise ValueError("Grade labels must be unique.")
        seen_minimums.add(minimum)
        seen_grades.add(grade.casefold())
        bands.append((float(minimum), grade.strip(), float(point)))

    if 0 not in seen_minimums:
        raise ValueError("Add a grade band starting at 0 to cover every mark.")
    return sorted(bands, reverse=True)


def _grade_for_percentage(percentage, grading_scale):
    for minimum, grade, point in grading_scale:
        if percentage >= minimum:
            return {"grade": grade, "grade_point": point}
    raise ValueError("The grading scale does not cover this percentage.")


def get_grade(
    percentage,
    grading_scale=GRADING_SCALE,
    passing_percentage=PASSING_PERCENTAGE,
):
    if not _is_number(percentage) or not 0 <= percentage <= 100:
        raise ValueError("Percentage must be between 0 and 100.")
    scale = validate_grading_configuration(grading_scale, passing_percentage)
    return _grade_for_percentage(percentage, scale)


def calculate_sgpa(
    subjects,
    grading_scale=GRADING_SCALE,
    passing_percentage=PASSING_PERCENTAGE,
):
    scale = validate_grading_configuration(grading_scale, passing_percentage)
    if not isinstance(subjects, (list, tuple)) or not subjects:
        raise ValueError("Add at least one subject before calculating SGPA.")

    subject_results = []
    seen_subjects = set()
    for subject in subjects:
        if not isinstance(subject, dict):
            raise ValueError("Each subject must have valid subject details.")
        name = subject.get("subject_name", "")
        if not isinstance(name, str):
            raise ValueError("Every subject needs a valid name.")
        name = name.strip()
        if not name:
            raise ValueError("Every subject needs a name.")
        if name.casefold() in seen_subjects:
            raise ValueError(f"Subject '{name}' is listed more than once.")
        seen_subjects.add(name.casefold())

        marks = subject.get("marks_obtained")
        maximum = subject.get("maximum_marks")
        credit = subject.get("credit")
        if not _is_number(marks) or marks <= 0:
            raise ValueError(f"{name}: marks obtained must be a positive number.")
        if not _is_number(maximum) or maximum <= 0:
            raise ValueError(f"{name}: maximum marks must be a positive number.")
        if marks > maximum:
            raise ValueError(f"{name}: marks obtained cannot exceed maximum marks.")
        if not _is_number(credit) or credit <= 0:
            raise ValueError(f"{name}: credit must be a positive number.")

        percentage = marks / maximum * 100
        grade_details = _grade_for_percentage(percentage, scale)
        subject_results.append(
            {
                "subject_name": name,
                "marks_obtained": float(marks),
                "maximum_marks": float(maximum),
                "credit": float(credit),
                "percentage": percentage,
                "grade": grade_details["grade"],
                "grade_point": grade_details["grade_point"],
                "passed": percentage >= passing_percentage,
            }
        )

    total_credits = sum(subject["credit"] for subject in subject_results)
    sgpa = sum(
        subject["credit"] * subject["grade_point"]
        for subject in subject_results
    ) / total_credits
    average_percentage = sum(
        subject["percentage"] for subject in subject_results
    ) / len(subject_results)
    overall_grade = _grade_for_percentage(average_percentage, scale)["grade"]

    return {
        "total_subjects": len(subject_results),
        "total_credits": total_credits,
        "overall_average_percentage": average_percentage,
        "sgpa": sgpa,
        "overall_grade": overall_grade,
        "result": "PASS"
        if all(subject["passed"] for subject in subject_results)
        else "FAIL",
        "subjects": subject_results,
    }
