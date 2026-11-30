"""main.py - menu-driven Student Record Management System, Version 3."""
import os

import file_handler
import student_ops as ops
from validators import (SUBJECTS, InvalidMenuChoiceError, validate_menu_choice)

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_FILE = os.path.join(BASE, "data", "students.csv")
REPORT_DIR = os.path.join(BASE, "reports")

MENU = """
===== Student Record Management System v3 =====
1. Add student            6. Class summary / ranking
2. Search student         7. Generate report card
3. Update student         8. Save data
4. Delete student         9. Reload data from file
5. List all students      0. Exit
"""
CHOICES = [str(i) for i in range(10)]


def ask_marks():
    return [input(f"  Marks in {s} (0-100): ") for s in SUBJECTS]


def do_add(records):
    roll = input("Roll number: ")
    name = input("Name: ")
    dept = input("Department: ")
    marks = ask_marks()
    attended = input("Classes attended: ")
    total = input("Total classes: ")
    rec = ops.add_student(records, roll, name, dept, marks, attended, total)
    file_handler.append_student(rec, DATA_FILE)  # persist immediately
    print(f"Added {rec['name']} (roll {rec['roll_no']}).")


def do_search(records):
    mode = input("Search by (r)oll number or (n)ame? ").strip().lower()
    if mode == "n":
        found = ops.search_by_name(records, input("Name contains: "))
        print("\n".join(f"{r['roll_no']}: {r['name']}" for r in found) or "No matches.")
    else:
        print(ops.generate_report(ops.search_student(records, input("Roll number: "))))


def do_update(records):
    roll = input("Roll number to update: ")
    ops.search_student(records, roll)  # fail early if missing
    name = input("New name (blank = keep): ") or None
    dept = input("New department (blank = keep): ") or None
    marks = {}
    for s in SUBJECTS:
        v = input(f"New {s} marks (blank = keep): ")
        if v.strip():
            marks[s] = v
    ops.update_student(records, roll, name=name, department=dept, marks=marks)
    file_handler.save_data(records, DATA_FILE)
    print("Record updated and saved.")


def do_delete(records):
    rec = ops.delete_student(records, input("Roll number to delete: "))
    file_handler.save_data(records, DATA_FILE)
    print(f"Deleted {rec['name']}.")


def do_list(records):
    if not records:
        print("No records yet.")
    for i, r in enumerate(sorted(records.values(), key=lambda r: r["roll_no"]), 1):
        avg = ops.calculate_average(r["marks"])
        print(f"{i:>3}. {r['roll_no']:<6}{r['name']:<20}{avg:>6.2f}  {ops.calculate_grade(avg)}")


def do_summary(records):
    s = ops.class_summary(records)
    if not s["count"]:
        return print("No records yet.")
    print(f"Students: {s['count']}  Class average: {s['class_average']}")
    print(f"Topper: {s['topper'][0]} ({s['topper'][1]})   Lowest: {s['lowest'][0]} ({s['lowest'][1]})")
    for rank, name in enumerate(s["ranking"], 1):
        print(f"  {rank}. {name}")


def do_report(records):
    rec = ops.search_student(records, input("Roll number: "))
    text = ops.generate_report(rec)
    print(text)
    print("Saved to", file_handler.save_report_card(text, rec["roll_no"], REPORT_DIR))


def main():
    records, skipped = file_handler.load_data(DATA_FILE)
    print(f"Loaded {len(records)} record(s).")
    if skipped:
        print(f"Warning: skipped corrupt rows {skipped}")
    actions = {"1": do_add, "2": do_search, "3": do_update, "4": do_delete,
               "5": do_list, "6": do_summary, "7": do_report}
    while True:
        print(MENU)
        try:
            choice = validate_menu_choice(input("Choice: "), CHOICES)
            if choice == "0":
                file_handler.save_data(records, DATA_FILE)
                print("Data saved. Goodbye!")
                break
            elif choice == "8":
                print(f"Saved {file_handler.save_data(records, DATA_FILE)} record(s).")
            elif choice == "9":
                records, skipped = file_handler.load_data(DATA_FILE)
                print(f"Reloaded {len(records)} record(s).")
            else:
                actions[choice](records)
        except (ValueError, KeyError) as err:   # all custom errors derive from these
            print(f"Error: {err.args[0] if err.args else err}")
        except OSError as err:
            print(f"File error: {err}")
        except (EOFError, KeyboardInterrupt):
            print("\nInput closed. Saving and exiting.")
            file_handler.save_data(records, DATA_FILE)
            break


if __name__ == "__main__":
    main()
