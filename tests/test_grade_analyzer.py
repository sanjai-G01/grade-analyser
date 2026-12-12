import unittest

from grade_analyzer import analyze_student, get_grade


class GradeAnalyzerTests(unittest.TestCase):
    def test_grade_boundaries(self):
        cases = [
            (100, "A"),
            (90, "A"),
            (89.99, "B"),
            (80, "B"),
            (79.99, "C"),
            (70, "C"),
            (69.99, "D"),
            (60, "D"),
            (59.99, "F"),
            (0, "F"),
        ]
        for average, expected_grade in cases:
            with self.subTest(average=average):
                self.assertEqual(get_grade(average), expected_grade)

    def test_calculates_total_average_and_pass_status(self):
        result = analyze_student("  Alex  ", {"Math": 80, "Science": 100})

        self.assertEqual(result["name"], "Alex")
        self.assertEqual(result["total"], 180)
        self.assertEqual(result["average"], 90)
        self.assertEqual(result["grade"], "A")
        self.assertEqual(result["status"], "PASS")

    def test_failing_one_subject_fails_the_student(self):
        result = analyze_student("Sam", {"Math": 100, "Science": 39})

        self.assertEqual(result["grade"], "F")
        self.assertEqual(result["status"], "FAIL")

    def test_rejects_empty_name(self):
        with self.assertRaises(ValueError):
            analyze_student("  ", {"Math": 80})

    def test_rejects_empty_marks(self):
        with self.assertRaises(ValueError):
            analyze_student("Alex", {})

    def test_rejects_marks_outside_range(self):
        for mark in (-1, 101):
            with self.subTest(mark=mark):
                with self.assertRaises(ValueError):
                    analyze_student("Alex", {"Math": mark})


if __name__ == "__main__":
    unittest.main()