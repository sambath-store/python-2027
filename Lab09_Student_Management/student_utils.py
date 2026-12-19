"""Custom utility module for managing student records and academic results."""


def add_student(
    students: list[dict[str, str | float]],
    student_id: str,
    name: str,
    score: float,
) -> dict[str, str | float]:
    """Create and add a new student record to the list."""
    if not student_id.strip():
        raise ValueError("Student ID cannot be empty.")
    if not name.strip():
        raise ValueError("Student name cannot be empty.")
    if not 0.0 <= score <= 100.0:
        raise ValueError("Score must be between 0 and 100.")
    if find_student_by_id(students, student_id) is not None:
        raise ValueError(f"Student ID '{student_id}' already exists.")

    student: dict[str, str | float] = {
        "student_id": student_id.strip(),
        "name": name.strip(),
        "score": float(score),
    }
    students.append(student)
    return student


def find_student_by_id(
    students: list[dict[str, str | float]],
    student_id: str,
) -> dict[str, str | float] | None:
    """Find and return a student record by ID, or None if not found."""
    target_id = student_id.strip()
    for student in students:
        if student["student_id"] == target_id:
            return student
    return None


def calculate_average(students: list[dict[str, str | float]]) -> float:
    """Calculate the average score of all students."""
    if not students:
        return 0.0
    total = sum(float(student["score"]) for student in students)
    return total / len(students)


def determine_grade(score: float) -> str:
    """Return letter grade based on numeric score (0-100)."""
    if not 0.0 <= score <= 100.0:
        raise ValueError("Score must be between 0 and 100.")
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    if score >= 50:
        return "E"
    return "F"


def get_top_student(
    students: list[dict[str, str | float]],
) -> dict[str, str | float] | None:
    """Return the student record with the highest score, or None if empty."""
    if not students:
        return None
    return max(students, key=lambda student: float(student["score"]))