"""file_handler.py - permanent storage using CSV files (Unit 3)."""
import csv
import os

from validators import SUBJECTS, validate_attendance, validate_marks, validate_roll_no

FIELDS = ["roll_no", "name", "department"] + SUBJECTS + ["attended", "total_classes"]


def _to_row(record):
    row = {"roll_no": record["roll_no"], "name": record["name"],
           "department": record["department"], "attended": record["attended"],
           "total_classes": record["total_classes"]}
    row.update(record["marks"])
    return row


def _from_row(row):
    """Convert a CSV row to a validated record (raises on bad data)."""
    attended, total = validate_attendance(row["attended"], row["total_classes"])
    return {"roll_no": validate_roll_no(row["roll_no"]), "name": row["name"].strip(),
            "department": row["department"].strip(),
            "marks": {s: validate_marks(row[s]) for s in SUBJECTS},
            "attended": attended, "total_classes": total}


def _ensure_folder(path):
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)


def save_data(records, path):
    """Write ALL records to `path`, replacing its contents."""
    _ensure_folder(path)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        for roll in sorted(records):
            writer.writerow(_to_row(records[roll]))
    return len(records)


def append_student(record, path):
    """Append a single record, writing the header if the file is new/empty."""
    _ensure_folder(path)
    new_file = not os.path.exists(path) or os.path.getsize(path) == 0
    with open(path, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if new_file:
            writer.writeheader()
        writer.writerow(_to_row(record))


def load_data(path):
    """Load records from `path`.

    Missing file  -> an empty store is created and {} returned.
    Corrupt rows  -> skipped with a warning; the program keeps running.
    Returns (records, skipped_row_numbers).
    """
    records, skipped = {}, []
    try:
        with open(path, newline="", encoding="utf-8") as f:
            for line_no, row in enumerate(csv.DictReader(f), start=2):
                try:
                    record = _from_row(row)
                    records[record["roll_no"]] = record
                except (ValueError, KeyError, TypeError, AttributeError):
                    skipped.append(line_no)
    except FileNotFoundError:
        save_data({}, path)  # create an empty data file with a header
    return records, skipped


def save_report_card(report_text, roll_no, folder):
    """Write a report card to <folder>/report_<roll>.txt and return the path."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, f"report_{roll_no}.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(report_text + "\n")
    return path
