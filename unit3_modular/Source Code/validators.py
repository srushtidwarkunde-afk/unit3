"""validators.py - input validation and custom exceptions (Unit 3)."""

SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer Science"]


class InvalidMarksError(ValueError):
    """Marks are not a number between 0 and 100."""


class InvalidRollNumberError(ValueError):
    """Roll number is not a positive whole number."""


class InvalidAttendanceError(ValueError):
    """Attendance values are inconsistent (e.g. attended > total)."""


class StudentNotFoundError(KeyError):
    """No student exists with the requested roll number."""


class DuplicateStudentError(ValueError):
    """A student with this roll number already exists."""


class InvalidMenuChoiceError(ValueError):
    """Menu option is not one of the allowed choices."""


def validate_roll_no(value):
    """Return roll number as int, or raise InvalidRollNumberError."""
    try:
        roll = int(str(value).strip())
    except (TypeError, ValueError):
        raise InvalidRollNumberError(f"Roll number must be a whole number, got {value!r}")
    if roll <= 0:
        raise InvalidRollNumberError("Roll number must be greater than zero")
    return roll


def validate_marks(value):
    """Return marks as float in [0, 100], or raise InvalidMarksError."""
    try:
        marks = float(value)
    except (TypeError, ValueError):
        raise InvalidMarksError(f"Marks must be numeric, got {value!r}")
    if marks != marks or not 0 <= marks <= 100:  # NaN check + range check
        raise InvalidMarksError(f"Marks must be between 0 and 100, got {value!r}")
    return marks


def validate_attendance(attended, total):
    """Return (attended, total) as ints after consistency checks."""
    try:
        attended, total = int(attended), int(total)
    except (TypeError, ValueError):
        raise InvalidAttendanceError("Attendance values must be whole numbers")
    if total <= 0 or attended < 0 or attended > total:
        raise InvalidAttendanceError(
            f"Need 0 <= attended <= total and total > 0 (got {attended}/{total})")
    return attended, total


def validate_name(name):
    name = str(name).strip()
    if not name:
        raise ValueError("Name cannot be empty")
    return name


def validate_menu_choice(choice, valid_choices):
    choice = str(choice).strip()
    if choice not in valid_choices:
        raise InvalidMenuChoiceError(
            f"Invalid choice {choice!r}. Choose one of: {', '.join(valid_choices)}")
    return choice
