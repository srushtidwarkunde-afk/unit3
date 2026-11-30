# Testing Report – Unit 3

Run with `python3 tests/test_unit3.py`. **Result: 20 tests, 20 passed, 0 failed.**

| Type | Tests | What is checked |
|---|---|---|
| Unit | `test_average`, `test_attendance`, `test_grade_boundaries` | Calculations (e.g. 45/50 → 90 %) |
| Boundary | grade cut-offs 90, 89.99, 80, 70, 60, 50, 49.99, 0, 100; marks 0, 100, −0.1, 100.1 | Edges of every range |
| Exception | `TestValidation` (4 tests), `test_add_invalid_marks_leaves_store_unchanged`, `test_update`, `test_delete` | Right exception type; store unchanged after failure |
| Module | `TestModules` (8 tests) | Add, duplicate, search, update, delete, ranking, empty class, report contents |
| File | `TestFiles` (5 tests) | Missing file auto-created, save/load round trip, append, corrupt rows skipped (lines 3 and 4), report file |
| Integration | `test_full_workflow_survives_restart` | add → update → delete → save → reload |

## Manual test cases (recorded in `screenshots/sample_run.txt`)
| # | Input | Expected | Actual |
|---|---|---|---|
| 1 | Add roll 101, valid data | Added | ✔ |
| 2 | Add roll 101 again | Duplicate error | ✔ |
| 3 | Marks = 105 | Marks error, nothing stored | ✔ |
| 4 | Menu `abc`, `42` | Invalid choice message | ✔ |
| 5 | Search roll 999 | Not found | ✔ |
| 6 | Search name "chit" | Chitra Nair listed | ✔ |
| 7 | Update Bo Lin's Physics to 72 | Saved to file | ✔ |
| 8 | Report for 103 | Avg 93.00, A+, 98 %, PASS; file in `reports/` | ✔ |
| 9 | Delete 102, exit, restart | 102 gone; remaining data reloaded | ✔ |

## Debugging notes
* Averages are verified by hand: Asha Rao (90+85+78+92+88)/5 = 86.6 → grade A.
* Boundary tests confirm the grade cut-offs use `>=` (exactly 90 → A+, 89.99 → A).
