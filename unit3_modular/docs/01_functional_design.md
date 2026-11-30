# Functional Design Document – Unit 3

## 1. Purpose
Convert the Student Record Management System into a modular program with permanent storage and graceful error handling.

## 2. Workflow followed
Problem Understanding → Algorithm Design → Flowchart → Pseudocode → Modular Design → Python Implementation → Testing → Documentation

## 3. Modules
| Module | File | Responsibility |
|---|---|---|
| Interface | `main.py` | Menu loop, reading input, printing output, catching errors |
| Operations | `student_ops.py` | Business logic: CRUD, average, grade, attendance, ranking, report text |
| Storage | `file_handler.py` | CSV save/load/append, report-card files |
| Validation | `validators.py` | Rules for roll number, marks, attendance, menu; custom exceptions |

Dependency direction: `main → student_ops → validators`, `main → file_handler → validators`. Operations never print or read input, so they are testable on their own.

## 4. Data design
In memory: `records = {roll_no: {roll_no, name, department, marks{subject: float}, attended, total_classes}}`.
On disk (`data/students.csv`): one row per student; columns `roll_no, name, department, Maths, Physics, Chemistry, English, Computer Science, attended, total_classes`.

## 5. Business rules
* Roll number: positive whole number, unique.
* Marks: number from 0 to 100 inclusive (5 subjects).
* Attendance: `0 ≤ attended ≤ total_classes`, `total_classes > 0`.
* Grade by average: A+ ≥ 90, A ≥ 80, B ≥ 70, C ≥ 60, D ≥ 50, otherwise F.
* Result: PASS if average ≥ 50 and every subject ≥ 35.

## 6. Persistence strategy
| Event | Action |
|---|---|
| Startup | `load_data()` (creates the file if missing; skips corrupt rows) |
| Add student | `append_student()` – appended immediately |
| Update / Delete | `save_data()` – whole file rewritten |
| Exit / Ctrl-D | `save_data()` |
| Report card | written to `reports/report_<roll>.txt` |

## 7. Built-in functions used
`sum`, `max`, `min`, `len`, `sorted`, `zip` (pairing subjects with marks), `enumerate` (numbered lists/rows).

## 8. Folder organisation
Source code → `src/`, Student data → `data/`, Reports → `reports/`, Documentation → `docs/`, Screenshots → `screenshots/`, Tests → `tests/`.
