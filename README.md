# Student Grade Analyzer

A small Python command-line project for collecting student marks and producing an academic performance report. Built as an original Week 1 internship project using Python's standard library.

## Features

- Enter multiple students and subjects in one run.
- Validate names, subject names, and marks from 0 to 100.
- Calculate each student's total and average.
- Assign grades from A to F and report pass/fail status.
- Show the class average and the student with the highest average.
- Run automated tests with `unittest`.

## Grading Rules

| Average | Grade |
| --- | --- |
| 90-100 | A |
| 80-89.99 | B |
| 70-79.99 | C |
| 60-69.99 | D |
| Below 60 | F |

A student passes only if every subject mark is at least 40. If any subject mark is below 40, the student's overall grade is F and their status is FAIL.

## Run

Python 3.9 or newer is recommended. No third-party packages are required.

From this folder, run:

```powershell
py grade_analyzer.py
```

Follow the prompts to enter the student count, subject names, and marks. Marks may include decimals.

## Test

```powershell
py -m unittest discover -s tests -v
```

## Project Structure

```text
grade-analyzer/
|-- grade_analyzer.py
|-- tests/
|   `-- test_grade_analyzer.py
|-- .gitignore
└-- README.md
```

## Publish to GitHub

Create an empty repository on GitHub named `student-grade-analyzer` (do not add a README or `.gitignore` there). Then run these commands from this project folder, replacing the username with your GitHub username:

```powershell
git init
git add .
git commit -m "Build student grade analyzer"
git branch -M main
git remote add origin https://github.com/<your-username>/student-grade-analyzer.git
git push -u origin main
```

After pushing, use the repository URL as your GitHub submission link. Add your own LinkedIn post URL to the internship dashboard after you publish your post.