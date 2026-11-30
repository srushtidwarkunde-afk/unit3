"""student_ops.py - core reusable student functions (Unit 3).

A record is a dict:
    {"roll_no": int, "name": str, "department": str,
     "marks": {subject: float}, "attended": int, "total_classes": int}
`records` is a dict keyed by roll number.
"""
from validators import (SUBJECTS, DuplicateStudentError, StudentNotFoundError,
                        validate_attendance, validate_marks, validate_name,
                        validate_roll_no)

GRADE_SCALE = [(90, "A+"), (80, "A"), (70, "B"), (60, "C"), (50, "D")]


def calculate_average(marks):
    """Average of a dict/list of marks. Returns 0.0 for empty input."""
    values = list(marks.values()) if isinstance(marks, dict) else list(marks)
    return sum(values) / len(values) if values else 0.0


def calculate_grade(average):
    """Map an average mark to a letter grade (A+ ... F)."""
    for cutoff, grade in GRADE_SCALE:
        if average >= cutoff:
            return grade
    return "F"


def calculate_attendance(record):
    """Attendance percentage for one record."""
    return round(100 * record["attended"] / record["total_classes"], 2)


def add_student(records, roll_no, name, department, marks, attended, total_classes):
    """Validate and add a student. Returns the new record."""
    roll = validate_roll_no(roll_no)
    if roll in records:
        raise DuplicateStudentError(f"Roll number {roll} already exists")
    clean_marks = {subj: validate_marks(m) for subj, m in zip(SUBJECTS, marks)}
    if len(clean_marks) != len(SUBJECTS):
        raise ValueError(f"Expected {len(SUBJECTS)} marks, got {len(list(marks))}")
    attended, total_classes = validate_attendance(attended, total_classes)
    record = {"roll_no": roll, "name": validate_name(name),
              "department": validate_name(department), "marks": clean_marks,
              "attended": attended, "total_classes": total_classes}
    records[roll] = record
    return record


def search_student(records, roll_no):
    """Find a student by roll number. Raises StudentNotFoundError."""
    roll = validate_roll_no(roll_no)
    if roll not in records:
        raise StudentNotFoundError(f"No student with roll number {roll}")
    return records[roll]


def search_by_name(records, text):
    """Case-insensitive partial name search. Returns a (possibly empty) list."""
    text = text.strip().lower()
    return [r for r in records.values() if text in r["name"].lower()]


def update_student(records, roll_no, name=None, department=None,
                   marks=None, attended=None, total_classes=None):
    """Update only the supplied fields. `marks` is {subject: value}."""
    record = search_student(records, roll_no)
    if name is not None:
        record["name"] = validate_name(name)
    if department is not None:
        record["department"] = validate_name(department)
    if marks:
        for subject, value in marks.items():
            if subject not in SUBJECTS:
                raise ValueError(f"Unknown subject {subject!r}")
            record["marks"][subject] = validate_marks(value)
    if attended is not None or total_classes is not None:
        att = record["attended"] if attended is None else attended
        tot = record["total_classes"] if total_classes is None else total_classes
        record["attended"], record["total_classes"] = validate_attendance(att, tot)
    return record


def delete_student(records, roll_no):
    """Remove and return a student. Raises StudentNotFoundError."""
    roll = validate_roll_no(roll_no)
    if roll not in records:
        raise StudentNotFoundError(f"No student with roll number {roll}")
    return records.pop(roll)


def rank_students(records):
    """Students sorted by average marks, highest first."""
    return sorted(records.values(),
                  key=lambda r: calculate_average(r["marks"]), reverse=True)


def class_summary(records):
    """Class-level statistics using sum/max/min/len/sorted built-ins."""
    if not records:
        return {"count": 0}
    averages = {r["name"]: calculate_average(r["marks"]) for r in records.values()}
    top = max(averages, key=averages.get)
    low = min(averages, key=averages.get)
    return {"count": len(records),
            "class_average": round(sum(averages.values()) / len(averages), 2),
            "topper": (top, round(averages[top], 2)),
            "lowest": (low, round(averages[low], 2)),
            "ranking": [name for name in sorted(averages, key=averages.get, reverse=True)]}


def generate_report(record):
    """Return a formatted report card (string) for one student."""
    avg = calculate_average(record["marks"])
    att = calculate_attendance(record)
    lines = ["=" * 44, "            STUDENT REPORT CARD",
             "=" * 44,
             f"Roll No    : {record['roll_no']}",
             f"Name       : {record['name']}",
             f"Department : {record['department']}", "-" * 44,
             f"{'No.':<4}{'Subject':<22}{'Marks':>8}", "-" * 44]
    for i, (subject, mark) in enumerate(record["marks"].items(), start=1):
        lines.append(f"{i:<4}{subject:<22}{mark:>8.1f}")
    lines += ["-" * 44,
              f"Highest    : {max(record['marks'].values()):.1f}",
              f"Lowest     : {min(record['marks'].values()):.1f}",
              f"Average    : {avg:.2f}",
              f"Grade      : {calculate_grade(avg)}",
              f"Attendance : {att:.2f}% ({record['attended']}/{record['total_classes']})",
              f"Result     : {'PASS' if avg >= 50 and min(record['marks'].values()) >= 35 else 'FAIL'}",
              "=" * 44]
    return "\n".join(lines)
