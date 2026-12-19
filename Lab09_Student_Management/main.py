"""Main entry point demonstrating the student_utils custom module."""

from student_utils import (
    add_student,
    calculate_average,
    determine_grade,
    find_student_by_id,
    get_top_student,
)


def display_students(students: list[dict[str, str | float]]) -> None:
    """Print all students along with their grades."""
    if not students:
        print("No students in the list.")
        return

    print("\n--- Student List ---")
    for student in students:
        score = float(student["score"])
        grade = determine_grade(score)
        print(
            f"ID: {student['student_id']} | Name: {student['name']} | "
            f"Score: {score:.2f} | Grade: {grade}"
        )


def main() -> None:
    """Run a demonstration of student management utility functions."""
    students: list[dict[str, str | float]] = []

    print("=== Lab 9: Student Management Utility Module ===")
    add_student(students, "ST001", "Dara", 85.5)
    add_student(students, "ST002", "Bopha", 92.0)
    add_student(students, "ST003", "Vuthy", 74.0)

    display_students(students)

    avg_score = calculate_average(students)
    print(f"\nAverage Score: {avg_score:.2f}")

    top_student = get_top_student(students)
    if top_student is not None:
        print(
            f"Top Student  : {top_student['name']} "
            f"({float(top_student['score']):.2f})"
        )

    found = find_student_by_id(students, "ST002")
    if found is not None:
        print(f"Search ST002 : Found {found['name']} - Score {found['score']}")
    else:
        print("Search ST002 : Not found")


if __name__ == "__main__":
    main()