"""Independent Study: Dictionary and Set Methods with Test Cases."""


def add_student_score(
    records: dict[str, float],
    student_id: str,
    score: float,
) -> None:
    """Add or update a student's score in the records dictionary."""
    if not 0.0 <= score <= 100.0:
        raise ValueError("Score must be between 0 and 100.")
    records[student_id] = score


def get_student_score(
    records: dict[str, float],
    student_id: str,
) -> float | None:
    """Retrieve a student's score safely using dict.get()."""
    return records.get(student_id)


def find_common_subjects(
    group_a: set[str],
    group_b: set[str],
) -> set[str]:
    """Return subjects shared by both groups using set intersection."""
    return group_a.intersection(group_b)


def find_unique_subjects(
    group_a: set[str],
    group_b: set[str],
) -> set[str]:
    """Return subjects only in group_a using set difference."""
    return group_a.difference(group_b)


def run_test_cases() -> None:
    """Run 3 test cases for dictionary and set operations."""
    # Test Case 1: Dictionary add, update, and get
    student_scores: dict[str, float] = {
        "ST01": 85.0,
        "ST02": 90.5,
    }
    add_student_score(student_scores, "ST03", 78.0)
    assert get_student_score(student_scores, "ST03") == 78.0
    assert get_student_score(student_scores, "ST99") is None
    print("Test Case 1 Passed: Dictionary add/get works correctly.")

    # Test Case 2: Dictionary validation (reject invalid score)
    try:
        add_student_score(student_scores, "ST04", 120.0)
        raise AssertionError("Test Case 2 Failed: Expected ValueError.")
    except ValueError:
        print("Test Case 2 Passed: Invalid score properly rejected.")

    # Test Case 3: Set methods (intersection, difference, union)
    python_students: set[str] = {"Dara", "Sokha", "Vanna"}
    web_students: set[str] = {"Sokha", "Malis", "Vanna"}

    common = find_common_subjects(python_students, web_students)
    only_python = find_unique_subjects(python_students, web_students)

    assert common == {"Sokha", "Vanna"}
    assert only_python == {"Dara"}
    print("Test Case 3 Passed: Set intersection and difference work correctly.")


def main() -> None:
    """Demonstrate dictionary/set methods and run test cases."""
    print("=== Independent Study: Dictionary & Set Methods ===")
    run_test_cases()


if __name__ == "__main__":
    main()