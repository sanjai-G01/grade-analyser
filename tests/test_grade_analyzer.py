import unittest

from grade_analyzer import (
    calculate_sgpa,
    get_grade,
    validate_grading_configuration,
)


class GradeCalculatorTests(unittest.TestCase):
    def test_grade_boundaries_and_grade_points(self):
        cases = [
            (100, "S", 10),
            (95, "S", 10),
            (94.99, "A+", 9),
            (85, "A+", 9),
            (84.99, "A", 8),
            (80, "A", 8),
            (79.99, "B+", 7),
            (75, "B+", 7),
            (74.99, "B", 6),
            (70, "B", 6),
            (69.99, "C+", 5),
            (65, "C+", 5),
            (64.99, "C", 4),
            (0, "C", 4),
        ]
        for percentage, grade, point in cases:
            with self.subTest(percentage=percentage):
                result = get_grade(percentage)
                self.assertEqual(result["grade"], grade)
                self.assertEqual(result["grade_point"], point)

    def test_calculates_credit_weighted_sgpa(self):
        result = calculate_sgpa(
            [
                {
                    "subject_name": "Mathematics",
                    "marks_obtained": 90,
                    "maximum_marks": 100,
                    "credit": 3,
                },
                {
                    "subject_name": "Science",
                    "marks_obtained": 80,
                    "maximum_marks": 100,
                    "credit": 1,
                },
            ]
        )

        self.assertEqual(result["total_subjects"], 2)
        self.assertEqual(result["total_credits"], 4)
        self.assertEqual(result["overall_average_percentage"], 85)
        self.assertEqual(result["sgpa"], 8.75)
        self.assertEqual(result["overall_grade"], "A+")
        self.assertEqual(result["result"], "PASS")
        self.assertEqual(
            [
                (subject["grade"], subject["grade_point"])
                for subject in result["subjects"]
            ],
            [("A+", 9), ("A", 8)],
        )
        self.assertNotIn("total_marks", result)

    def test_averages_subject_percentages_with_different_maximum_marks(self):
        result = calculate_sgpa(
            [
                {
                    "subject_name": "Mathematics",
                    "marks_obtained": 80,
                    "maximum_marks": 100,
                    "credit": 2,
                },
                {
                    "subject_name": "Science",
                    "marks_obtained": 45,
                    "maximum_marks": 50,
                    "credit": 2,
                },
            ]
        )

        self.assertEqual(result["overall_average_percentage"], 85)
        self.assertEqual(
            [subject["percentage"] for subject in result["subjects"]],
            [80, 90],
        )

    def test_fails_when_any_subject_is_below_passing_percentage(self):
        result = calculate_sgpa(
            [
                {
                    "subject_name": "Mathematics",
                    "marks_obtained": 70,
                    "maximum_marks": 100,
                    "credit": 3,
                },
                {
                    "subject_name": "Science",
                    "marks_obtained": 39,
                    "maximum_marks": 100,
                    "credit": 1,
                },
            ]
        )

        self.assertEqual(result["result"], "FAIL")

    def test_rejects_empty_subject_list(self):
        with self.assertRaisesRegex(ValueError, "at least one subject"):
            calculate_sgpa([])

    def test_rejects_missing_subject_name(self):
        with self.assertRaisesRegex(ValueError, "needs a name"):
            calculate_sgpa(
                [
                    {
                        "subject_name": " ",
                        "marks_obtained": 70,
                        "maximum_marks": 100,
                        "credit": 3,
                    }
                ]
            )

    def test_rejects_missing_marks_maximum_or_credit(self):
        complete_subject = {
            "subject_name": "Mathematics",
            "marks_obtained": 70,
            "maximum_marks": 100,
            "credit": 3,
        }
        for field in ("marks_obtained", "maximum_marks", "credit"):
            with self.subTest(field=field):
                subject = dict(complete_subject)
                del subject[field]
                with self.assertRaises(ValueError):
                    calculate_sgpa([subject])

    def test_rejects_marks_exceeding_maximum(self):
        with self.assertRaisesRegex(ValueError, "cannot exceed"):
            calculate_sgpa(
                [
                    {
                        "subject_name": "Mathematics",
                        "marks_obtained": 101,
                        "maximum_marks": 100,
                        "credit": 3,
                    }
                ]
            )

    def test_rejects_non_positive_or_non_finite_values(self):
        valid = {
            "subject_name": "Mathematics",
            "marks_obtained": 70,
            "maximum_marks": 100,
            "credit": 3,
        }
        cases = [
            ("marks_obtained", 0),
            ("marks_obtained", -1),
            ("marks_obtained", float("inf")),
            ("maximum_marks", 0),
            ("maximum_marks", -10),
            ("credit", 0),
            ("credit", -1),
            ("credit", float("nan")),
        ]
        for field, value in cases:
            with self.subTest(field=field, value=value):
                subject = dict(valid)
                subject[field] = value
                with self.assertRaises(ValueError):
                    calculate_sgpa([subject])

    def test_rejects_duplicate_subject_names(self):
        subject = {
            "subject_name": "Math",
            "marks_obtained": 70,
            "maximum_marks": 100,
            "credit": 3,
        }
        duplicate = dict(subject, subject_name=" math ")

        with self.assertRaisesRegex(ValueError, "more than once"):
            calculate_sgpa([subject, duplicate])

    def test_accepts_custom_grading_rules(self):
        scale = ((80, "Honors", 5), (0, "Other", 2))
        result = calculate_sgpa(
            [
                {
                    "subject_name": "Mathematics",
                    "marks_obtained": 85,
                    "maximum_marks": 100,
                    "credit": 3,
                }
            ],
            grading_scale=scale,
            passing_percentage=70,
        )

        self.assertEqual(result["subjects"][0]["grade"], "Honors")
        self.assertEqual(result["sgpa"], 5)
        self.assertEqual(result["result"], "PASS")

    def test_rejects_grading_scale_without_zero_boundary(self):
        with self.assertRaisesRegex(ValueError, "starting at 0"):
            validate_grading_configuration(((50, "Pass", 5),))

    def test_rejects_invalid_passing_percentage(self):
        with self.assertRaisesRegex(ValueError, "between 0 and 100"):
            validate_grading_configuration(passing_percentage=101)


if __name__ == "__main__":
    unittest.main()
