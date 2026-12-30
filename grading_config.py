"""
Editable example grading settings.

These are not official Anna University or college rules. Replace the values
with the grading scale and pass requirement used by your institution.
"""

# Each entry is (minimum percentage, grade label, grade point).
# The supplied cutoffs are used where provided. C+ at 65 and the grade
# points are generic editable examples, not official college rules.
GRADING_SCALE = (
    (95, "S", 10),
    (85, "A+", 9),
    (80, "A", 8),
    (75, "B+", 7),
    (70, "B", 6),
    (65, "C+", 5),
    (0, "C", 4),
)

# Kept from the previous analyzer's 40% pass mark.
PASSING_PERCENTAGE = 40
