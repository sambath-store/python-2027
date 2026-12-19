"""Lab 8: Modular Student Grade Calculator."""

from math import isfinite


def validate_score(score: float) -> None:
    """
    Validate a student's score.

    Args:
        score: The student's score.

    Raises:
        ValueError: If score is not between 0 and 100.
    """
    if not isfinite(score) or not 0 <= score <= 100:
        raise ValueError("Score must be between 0 and 100.")


def determine_grade(
    score: float,
    pass_mark: float = 50.0
) -> str:
    """
    Determine a student's letter grade.

    Args:
        score: The student's score.
        pass_mark: The minimum passing score.

    Returns:
        A letter grade: A, B, C, or F.
    """
    validate_score(score)

    if not isfinite(pass_mark) or not 0 <= pass_mark <= 70:
        raise ValueError("Pass mark must be between 0 and 70.")

    if score < pass_mark:
        return "F"
    elif score >= 85:
        return "A"
    elif score >= 70:
        return "B"
    else:
        return "C"


def display_student_result(
    name: str,
    score: float,
    pass_mark: float = 50.0
) -> None:
    """Display a student's score and grade."""
    grade = determine_grade(score, pass_mark)

    print(
        f"Name: {name} | "
        f"Score: {score:.1f} | "
        f"Grade: {grade}"
    )


def main() -> None:
    """Run the student grade calculator."""
    students: dict[str, float] = {
        "Dara": 88.0,
        "Sokha": 74.5,
        "Vanna": 45.0,
        "Malis": 92.0
    }

    print("=== Student Grade Calculator ===")

    for name, score in students.items():
        display_student_result(name, score)


if __name__ == "__main__":
    main()