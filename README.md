# Grade Evaluator & Archiver

A lightweight setup to evaluate student grade CSV files, calculate final standing and GPA, and cleanly archive past grade data using a Bash script.

## Project Structure

- `grade-evaluator.py`: Reads course grade files, validates scores and category weights, computes GPA, determines pass/fail standing, and flags eligible resubmissions.
- `organizer.sh`: A shell script that moves processed CSV files to an `archive/` folder with a date/time timestamp, resets `grades.csv`, and logs actions in `organizer.log`.
- `README.md`: Instructions on how to set up and run everything.

---

## What the Python Evaluator Checks

To keep grade calculations accurate, `grade-evaluator.py` enforces a few key rules:

- **Valid Scores**: All individual assignment grades must fall between `0` and `100`.
- **Weight Distribution**: Total assignment weights must equal `100%` (Formative = `60%`, Summative = `40%`).
- **Pass / Fail Logic**: To pass, a student needs at least `50%` in **both** categories ($\ge 30/60$ Formative and $\ge 20/40$ Summative). Scoring high overall while failing one category results in a overall failure.
- **Resubmission Eligibility**: If a student fails any formative assignments ($< 50\%$), the script identifies which failed formative has the highest weight for a resubmission. If there's a tie, it lists all of them.

---

## CSV File Format

Make sure your `grades.csv` is placed in the root directory and formatted like this:

```csv
assignment,group,score,weight
Quiz 1,Formative,80,20
Assignment 1,Formative,40,40
Exam 1,Summative,70,40
