# Function Library Reference – Unit 3

## student_ops.py
| Function | Parameters | Returns | Raises |
|---|---|---|---|
| `add_student(records, roll_no, name, department, marks, attended, total_classes)` | store + raw values; `marks` is a list in `SUBJECTS` order | new record | `DuplicateStudentError`, `InvalidRollNumberError`, `InvalidMarksError`, `InvalidAttendanceError`, `ValueError` |
| `search_student(records, roll_no)` | store, roll | record | `InvalidRollNumberError`, `StudentNotFoundError` |
| `search_by_name(records, text)` | store, partial name | list of records (may be empty) | – |
| `update_student(records, roll_no, name=None, department=None, marks=None, attended=None, total_classes=None)` | only supplied fields change | updated record | as above |
| `delete_student(records, roll_no)` | store, roll | removed record | `StudentNotFoundError` |
| `calculate_average(marks)` | dict or list | float (0.0 if empty) | – |
| `calculate_grade(average)` | float | `"A+"`…`"F"` | – |
| `calculate_attendance(record)` | record | percentage (2 dp) | – |
| `rank_students(records)` | store | list sorted by average, high→low | – |
| `class_summary(records)` | store | dict: count, class_average, topper, lowest, ranking | – |
| `generate_report(record)` | record | report-card string | – |

## file_handler.py
| Function | Description |
|---|---|
| `save_data(records, path)` | Rewrite the whole CSV; returns number of rows |
| `append_student(record, path)` | Append one row (header written if file is new) |
| `load_data(path)` | Returns `(records, skipped_line_numbers)`; creates the file if missing |
| `save_report_card(text, roll_no, folder)` | Writes `report_<roll>.txt`; returns its path |

## validators.py
`validate_roll_no`, `validate_marks`, `validate_attendance`, `validate_name`, `validate_menu_choice` plus the exception classes listed in the Exception Handling Report.
