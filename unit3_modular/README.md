# Student Record Management System – Version 3
**Modular Programming and Persistent Data Management** (Assignment 6615)

A menu-driven console application split into reusable modules. Records are stored permanently in a CSV file and every runtime error is handled so the program keeps running.

## Run
```bash
cd unit3_modular
python3 src/main.py          # start the application
python3 tests/test_unit3.py  # run the 20 automated tests
```
Developed and tested on Python 3.12 (standard library only).

## Features
Add / search (by roll number or name) / update / delete students · calculate average and grade · attendance percentage · class summary and ranking · report cards saved to `reports/` · automatic save and reload from `data/students.csv`.

## Project structure
```
unit3_modular/
├── src/
│   ├── main.py          # menu + user interaction
│   ├── student_ops.py   # add/search/update/delete, average, grade, report
│   ├── file_handler.py  # save_data, load_data, append, report-card files
│   └── validators.py    # validation functions + custom exceptions
├── data/students.csv    # permanent student/marks/attendance storage
├── reports/             # generated report cards (report_<roll>.txt)
├── docs/                # design documents (see below)
├── tests/test_unit3.py  # unit, module, file, exception, boundary, integration tests
└── screenshots/sample_run.txt   # recorded session incl. invalid inputs
```

## Documentation
| File | Content |
|---|---|
| docs/01_functional_design.md | Functional Design Document (modules, data, rules) |
| docs/02_algorithms_pseudocode.md | Algorithm Design Report + Pseudocode Document |
| docs/03_flowcharts.md | Flowchart Collection (Mermaid) |
| docs/04_function_reference.md | Function Library documentation |
| docs/05_exception_handling_report.md | Exception Handling Report |
| docs/06_testing_report.md | Testing Report |
