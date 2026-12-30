# Grade Calculator

Grade Calculator is a simple Streamlit app for calculating subject grades and SGPA. It asks only for subject details and does not collect personal information or save results to a database.

## Features

- Add or remove subjects.
- Enter subject name, marks obtained, maximum marks, and credit.
- Validate required values, positive marks and credits, and marks not exceeding maximum marks.
- Calculate each subject's percentage, grade, and grade point.
- Calculate total subjects, total credits, overall average percentage, SGPA, overall grade, and pass/fail result.
- Display a subject-wise results table.
- Configure grade boundaries, grade points, and the passing percentage.
- Responsive interface without charts or sample results.

## Formulas

For each subject:

```text
Subject percentage = Marks obtained / Maximum marks * 100
```

SGPA uses the credit-weighted grade point average:

```text
SGPA = Sum(Subject credit * Subject grade point) / Total credits
```

Overall average percentage is the arithmetic mean of the subject percentages. The app does not calculate or display a grand total of marks. Overall result is PASS only if every subject meets the configured passing percentage.

## Grading configuration

The included scale is a **generic editable example**, not an official Anna University or college grading system. It uses the cutoffs supplied for S, A+, A, B+, and B. The C+ cutoff and grade points below are example values for calculation only.

| Minimum percentage | Grade | Example grade point |
| --- | --- | --- |
| 95 | S | 10 |
| 85 | A+ | 9 |
| 80 | A | 8 |
| 75 | B+ | 7 |
| 70 | B | 6 |
| 65 | C+ | 5 |
| 0 | C | 4 |

The default passing percentage remains 40%. Update `GRADING_SCALE` and `PASSING_PERCENTAGE` in [grading_config.py](grading_config.py) to match your college's actual rules. The scale must include a boundary starting at 0, and boundaries should not repeat.

## Technologies

- Python 3.11+
- Streamlit
- Python `unittest`

## Installation

Open PowerShell in the project folder. Optionally create a virtual environment:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install Streamlit:

```powershell
py -m pip install -r requirements.txt
```

## Run

```powershell
py -m streamlit run app.py
```

Enter one row per subject. Marks obtained, maximum marks, and credit must be greater than zero; marks obtained cannot exceed maximum marks. Add or remove rows as needed, then select **Calculate SGPA**.

## Test

```powershell
py -m unittest discover -s tests -v
```

Tests cover grade boundaries and points, credit-weighted SGPA, pass/fail, invalid and empty inputs, custom grading rules, and validation.

## Project structure

```text
grade-analyser/
|-- app.py
|-- grade_analyzer.py
|-- grading_config.py
|-- requirements.txt
`-- tests/
    `-- test_grade_analyzer.py
```
