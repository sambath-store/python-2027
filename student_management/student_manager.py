"""StudentManager class handling CRUD operations and JSON persistence."""

import json
from pathlib import Path
from student import Student, VALID_GENDERS


class StudentManager:
    """Manage a list of Student objects with JSON save/load support."""

    def __init__(self, file_path: str = "students.json") -> None:
        """Initialize manager with a JSON file path and empty student list."""
        self.file_path = Path(file_path)
        self.students: list[Student] = []

    def add_student(self, student: Student) -> None:
        """Add a new student if the student_id does not already exist."""
        if self.search_student(student.student_id) is not None:
            raise ValueError(f"Student ID '{student.student_id}' already exists.")
        self.students.append(student)

    def get_all_students(self) -> list[Student]:
        """Return all students."""
        return self.students

    def search_student(self, student_id: str) -> Student | None:
        """Find and return a student by ID, or None if not found."""
        for student in self.students:
            if student.student_id == student_id.strip():
                return student
        return None

    def update_student(
        self,
        student_id: str,
        name: str | None = None,
        gender: str | None = None,
        score: float | None = None,
    ) -> bool:
        """Update an existing student's fields. Return True if updated."""
        student = self.search_student(student_id)
        if student is None:
            return False

        if name is not None and name.strip():
            student.name = name.strip()
        if gender is not None:
            if gender not in VALID_GENDERS:
                raise ValueError(f"Gender must be one of {VALID_GENDERS}.")
            student.gender = gender
        if score is not None:
            if not 0.0 <= score <= 100.0:
                raise ValueError("Score must be between 0 and 100.")
            student.score = float(score)

        return True

    def delete_student(self, student_id: str) -> bool:
        """Delete a student by ID. Return True if deleted."""
        student = self.search_student(student_id)
        if student is None:
            return False
        self.students.remove(student)
        return True

    def calculate_average(self) -> float:
        """Calculate and return the average score of all students."""
        if not self.students:
            return 0.0
        total = sum(student.score for student in self.students)
        return total / len(self.students)

    def save_to_json(self) -> None:
        """Save all student records to the JSON file."""
        data = [student.to_dict() for student in self.students]
        with self.file_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

    def load_from_json(self) -> None:
        """Load student records from the JSON file if it exists."""
        if not self.file_path.exists():
            self.students = []
            return

        with self.file_path.open("r", encoding="utf-8") as file:
            raw_data = json.load(file)

        self.students = [Student.from_dict(item) for item in raw_data]