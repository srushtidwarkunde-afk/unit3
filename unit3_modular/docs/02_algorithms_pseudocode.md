# Algorithm Design Report and Pseudocode – Unit 3

## A. Student registration (add_student)
**Algorithm**
1. Read roll number, name, department, five marks, attended, total.
2. Validate roll number; if already present → error.
3. Validate each mark (0–100); validate attendance.
4. Build record, store in `records`, append to file.

**Pseudocode**
```
FUNCTION add_student(records, roll, name, dept, marks, attended, total)
    roll ← validate_roll_no(roll)
    IF roll IN records THEN RAISE DuplicateStudentError
    FOR EACH (subject, m) IN zip(SUBJECTS, marks)
        clean[subject] ← validate_marks(m)          // raises InvalidMarksError
    (attended, total) ← validate_attendance(attended, total)
    records[roll] ← {roll, name, dept, clean, attended, total}
    RETURN records[roll]
END FUNCTION
```

## B. Record searching (search_student)
```
FUNCTION search_student(records, roll)
    roll ← validate_roll_no(roll)
    IF roll NOT IN records THEN RAISE StudentNotFoundError
    RETURN records[roll]
END FUNCTION
```
Name search: lower-case both texts, return every record whose name contains the text.

## C. Update (update_student)
```
FUNCTION update_student(records, roll, changes)
    rec ← search_student(records, roll)
    FOR EACH field IN changes
        IF field is a mark THEN rec.marks[subject] ← validate_marks(value)
        ELSE rec[field] ← validated value
    RETURN rec
```

## D. Delete (delete_student)
```
FUNCTION delete_student(records, roll)
    roll ← validate_roll_no(roll)
    IF roll NOT IN records THEN RAISE StudentNotFoundError
    RETURN records.pop(roll)
```

## E. Marks calculation and grade generation
```
FUNCTION calculate_average(marks)
    IF marks is empty THEN RETURN 0
    RETURN sum(marks) / len(marks)

FUNCTION calculate_grade(avg)
    FOR EACH (cutoff, grade) IN [(90,A+),(80,A),(70,B),(60,C),(50,D)]
        IF avg ≥ cutoff THEN RETURN grade
    RETURN F
```

## F. Attendance calculation
```
percentage ← 100 × attended / total_classes      (rounded to 2 decimals)
```

## G. Save data
```
FUNCTION save_data(records, path)
    create folder if needed
    OPEN path for writing
    WRITE header
    FOR EACH roll IN sorted(records) WRITE row
    CLOSE
```

## H. Load data
```
FUNCTION load_data(path)
    TRY
        OPEN path for reading
        FOR EACH (line_no, row) IN enumerate(rows, start=2)
            TRY  records[row.roll] ← validate(row)
            CATCH invalid row  →  append line_no to skipped
    CATCH FileNotFoundError  →  create empty file with header
    RETURN records, skipped
```

## I. Generate report card
```
FUNCTION generate_report(rec)
    avg ← calculate_average(rec.marks)
    PRINT header, identity
    FOR EACH (i, subject, mark) IN enumerate(rec.marks)  PRINT row
    PRINT max, min, avg, calculate_grade(avg), attendance %
    result ← PASS IF avg ≥ 50 AND min(marks) ≥ 35 ELSE FAIL
```

## J. Main loop
```
records ← load_data(file)
LOOP
    SHOW menu
    TRY
        choice ← validate_menu_choice(INPUT)
        IF choice = 0 THEN save_data; BREAK
        run the matching function
    CATCH ValueError / KeyError / OSError → PRINT message      // program continues
END LOOP
```
