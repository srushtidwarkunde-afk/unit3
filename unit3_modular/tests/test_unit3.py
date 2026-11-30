"""Unit, module, file, exception, boundary and integration tests for Unit 3."""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import file_handler as fh
import student_ops as ops
from validators import *  # noqa: F401,F403

GOOD = dict(roll_no=1, name="Asha Rao", department="CSE",
            marks=[90, 85, 78, 92, 88], attended=45, total_classes=50)


def fresh():
    records = {}
    ops.add_student(records, **GOOD)
    return records


class TestCalculations(unittest.TestCase):          # unit tests
    def test_average(self):
        self.assertEqual(ops.calculate_average([80, 90, 100]), 90)
        self.assertEqual(ops.calculate_average({}), 0.0)

    def test_grade_boundaries(self):                  # boundary tests
        cases = {100: "A+", 90: "A+", 89.99: "A", 80: "A", 70: "B", 60: "C",
                 50: "D", 49.99: "F", 0: "F"}
        for avg, grade in cases.items():
            self.assertEqual(ops.calculate_grade(avg), grade, avg)

    def test_attendance(self):
        self.assertEqual(ops.calculate_attendance(fresh()[1]), 90.0)


class TestValidation(unittest.TestCase):              # exception tests
    def test_marks_boundaries(self):
        self.assertEqual(validate_marks(0), 0)
        self.assertEqual(validate_marks(100), 100)
        for bad in (-0.1, 100.1, "abc", None, float("nan")):
            with self.assertRaises(InvalidMarksError):
                validate_marks(bad)

    def test_roll_numbers(self):
        self.assertEqual(validate_roll_no(" 12 "), 12)
        for bad in ("abc", 0, -5, "", None, "1.5"):
            with self.assertRaises(InvalidRollNumberError):
                validate_roll_no(bad)

    def test_attendance_rules(self):
        with self.assertRaises(InvalidAttendanceError):
            validate_attendance(51, 50)
        with self.assertRaises(InvalidAttendanceError):
            validate_attendance(0, 0)

    def test_menu(self):
        self.assertEqual(validate_menu_choice("3", ["1", "3"]), "3")
        with self.assertRaises(InvalidMenuChoiceError):
            validate_menu_choice("x", ["1", "3"])


class TestModules(unittest.TestCase):                 # module tests
    def test_add_and_duplicate(self):
        records = fresh()
        with self.assertRaises(DuplicateStudentError):
            ops.add_student(records, **GOOD)

    def test_add_invalid_marks_leaves_store_unchanged(self):
        records = {}
        bad = dict(GOOD, marks=[90, 85, 105, 92, 88])
        with self.assertRaises(InvalidMarksError):
            ops.add_student(records, **bad)
        self.assertEqual(records, {})

    def test_search(self):
        records = fresh()
        self.assertEqual(ops.search_student(records, "1")["name"], "Asha Rao")
        with self.assertRaises(StudentNotFoundError):
            ops.search_student(records, 99)
        self.assertEqual(len(ops.search_by_name(records, "ASHA")), 1)
        self.assertEqual(ops.search_by_name(records, "zzz"), [])

    def test_update(self):
        records = fresh()
        ops.update_student(records, 1, name="Asha R", marks={"Maths": 100})
        self.assertEqual(records[1]["name"], "Asha R")
        self.assertEqual(records[1]["marks"]["Maths"], 100)
        with self.assertRaises(InvalidMarksError):
            ops.update_student(records, 1, marks={"Maths": 101})
        with self.assertRaises(StudentNotFoundError):
            ops.update_student(records, 7, name="X")

    def test_delete(self):
        records = fresh()
        ops.delete_student(records, 1)
        self.assertEqual(records, {})
        with self.assertRaises(StudentNotFoundError):
            ops.delete_student(records, 1)

    def test_summary_and_ranking(self):
        records = fresh()
        ops.add_student(records, 2, "Bo Lin", "ECE", [50, 60, 55, 45, 65], 30, 50)
        s = ops.class_summary(records)
        self.assertEqual(s["count"], 2)
        self.assertEqual(s["topper"][0], "Asha Rao")
        self.assertEqual(s["lowest"][0], "Bo Lin")
        self.assertEqual(s["ranking"], ["Asha Rao", "Bo Lin"])
        self.assertEqual(ops.class_summary({}), {"count": 0})

    def test_report_contents(self):
        text = ops.generate_report(fresh()[1])
        for expected in ("Asha Rao", "Average    : 86.60", "Grade      : A",
                         "90.00%", "PASS"):
            self.assertIn(expected, text)


class TestFiles(unittest.TestCase):                   # file tests
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.tmp.name, "data", "students.csv")

    def tearDown(self):
        self.tmp.cleanup()

    def test_missing_file_is_created(self):
        records, skipped = fh.load_data(self.path)
        self.assertEqual((records, skipped), ({}, []))
        self.assertTrue(os.path.exists(self.path))

    def test_save_load_round_trip(self):
        records = fresh()
        fh.save_data(records, self.path)
        loaded, skipped = fh.load_data(self.path)
        self.assertEqual(loaded, records)
        self.assertEqual(skipped, [])

    def test_append(self):
        records = fresh()
        fh.append_student(records[1], self.path)
        ops.add_student(records, 2, "Bo Lin", "ECE", [50] * 5, 30, 50)
        fh.append_student(records[2], self.path)
        loaded, _ = fh.load_data(self.path)
        self.assertEqual(sorted(loaded), [1, 2])

    def test_corrupt_rows_skipped(self):
        fh.save_data(fresh(), self.path)
        with open(self.path, "a", encoding="utf-8") as f:
            f.write("2,Bad Row,CSE,abc,1,1,1,1,5,10\n")   # non-numeric marks
            f.write("3,Short\n")                          # missing columns
        loaded, skipped = fh.load_data(self.path)
        self.assertEqual(list(loaded), [1])
        self.assertEqual(skipped, [3, 4])

    def test_report_card_file(self):
        out = fh.save_report_card("hello", 1, os.path.join(self.tmp.name, "rep"))
        self.assertTrue(out.endswith("report_1.txt"))
        with open(out, encoding="utf-8") as f:
            self.assertEqual(f.read().strip(), "hello")


class TestIntegration(unittest.TestCase):             # integration test
    def test_full_workflow_survives_restart(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "s.csv")
            records, _ = fh.load_data(path)
            ops.add_student(records, **GOOD)
            ops.add_student(records, 2, "Bo Lin", "ECE", [50] * 5, 30, 50)
            ops.update_student(records, 2, marks={"Physics": 95})
            ops.delete_student(records, 1)
            fh.save_data(records, path)
            reloaded, _ = fh.load_data(path)             # simulated restart
            self.assertEqual(list(reloaded), [2])
            self.assertEqual(reloaded[2]["marks"]["Physics"], 95.0)
            self.assertIn("Bo Lin", ops.generate_report(reloaded[2]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
