"""Student model definition for the Student Management System."""

VALID_GENDERS: tuple[str, ...] = ("Male", "Female", "Other")


class Student:
    """Represent a single student record."""

    def __init__(
        self,
        student_id: str,
        name: str,
        gender: str,
        score: float,
    ) -> None:
        """Initialize a Student instance with validation."""
        if not student_id.strip():
            raise ValueError("Student ID cannot be empty.")
        if not name.strip():
            raise ValueError("Student name cannot be empty.")
        if gender not in VALID_GENDERS:
            raise ValueError(f"Gender must be one of {VALID_GENDERS}.")
        if not 0.0 <= score <= 100.0:
            raise ValueError("Score must be between 0 and 100.")

        self.student_id = student_id.strip()
        self.name = name.strip()
        self.gender = gender
        self.score = float(score)

    def to_dict(self) -> dict[str, str | float]:
        """Convert the student object to a dictionary for JSON storage."""
        return {
            "student_id": self.student_id,
            "name": self.name,
            "gender": self.gender,
            "score": self.score,
        }

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> "Student":
        """Create a Student object from a dictionary."""
        return cls(
            student_id=str(data["student_id"]),
            name=str(data["name"]),
            gender=str(data["gender"]),
            score=float(data["score"]),
        )