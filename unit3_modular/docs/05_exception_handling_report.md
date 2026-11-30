# Exception Handling Report – Unit 3

| Runtime error | Exception | Raised in | Handled in | Behaviour |
|---|---|---|---|---|
| Marks not numeric / outside 0–100 | `InvalidMarksError` (ValueError) | `validate_marks` | `main` loop | Message shown; **nothing is stored** |
| Roll number not a positive integer | `InvalidRollNumberError` (ValueError) | `validate_roll_no` | `main` loop | Message shown, menu continues |
| Student does not exist | `StudentNotFoundError` (KeyError) | `search_student`, `delete_student` | `main` loop | "No student with roll number N" |
| Duplicate roll number | `DuplicateStudentError` (ValueError) | `add_student` | `main` loop | Record rejected |
| Attended > total, total ≤ 0 | `InvalidAttendanceError` (ValueError) | `validate_attendance` | `main` loop | Record rejected |
| Invalid menu choice | `InvalidMenuChoiceError` (ValueError) | `validate_menu_choice` | `main` loop | Lists valid choices |
| Data file missing | `FileNotFoundError` | `load_data` | `load_data` | Empty file created, app starts normally |
| Corrupt / incomplete CSV row | ValueError / KeyError | `_from_row` | `load_data` | Row skipped, line numbers reported at startup |
| Disk / permission problem | `OSError` | file functions | `main` loop | "File error: …" shown |
| Input stream closed (Ctrl-D / Ctrl-C) | `EOFError`, `KeyboardInterrupt` | `input()` | `main` loop | Data saved, clean exit |

**Design decisions**
* Validation happens *before* any change, so a failed operation never leaves half-written data.
* Custom exceptions inherit from `ValueError`/`KeyError`, so one `except` in the main loop covers all of them while the tests can still assert the exact type.
* Evidence: `screenshots/sample_run.txt` shows duplicate roll, marks = 105, menu input `abc`/`42` and unknown roll `999` all rejected without crashing.
