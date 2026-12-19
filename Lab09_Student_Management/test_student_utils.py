"""Unit tests for the student_utils module."""

import unittest
from student_utils import (
    add_student,
    calculate_average,
    determine_grade,
    find_student_by_id,
    get_top_student,
)


class TestStudentUtils(unittest.TestCase):
    """Test cases for student management utility functions."""

    def setUp(self) -> None:
        """Prepare a sample student list before each test."""
        self.students: list[dict[str, str | float]] = []
        add_student(self.students, "ST001", "Dara", 85.0)
        add_student(self.students, "ST002", "Bopha", 95.0)

    def test_add_duplicate_student_raises_error(self) -> None:
        """Adding an existing student ID should raise ValueError."""
        with self.assertRaises(ValueError):
            add_student(self.students, "ST001", "Sokha", 70.0)

    def test_find_student_by_id(self) -> None:
        """Test finding existing and non-existing student IDs."""
        found = find_student_by_id(self.students, "ST001")
        self.assertIsNotNone(found)
        assert found is not None
        self.assertEqual(found["name"], "Dara")
        self.assertIsNone(find_student_by_id(self.students, "ST999"))

    def test_calculate_average(self) -> None:
        """Test average calculation for non-empty and empty lists."""
        self.assertAlmostEqual(calculate_average(self.students), 90.0)
        self.assertEqual(calculate_average([]), 0.0)

    def test_determine_grade(self) -> None:
        """Test letter grade mapping and invalid score validation."""
        self.assertEqual(determine_grade(95), "A")
        self.assertEqual(determine_grade(82), "B")
        self.assertEqual(determine_grade(71), "C")
        self.assertEqual(determine_grade(45), "F")
        with self.assertRaises(ValueError):
            determine_grade(105)

    def test_get_top_student(self) -> None:
        """Test identifying the highest-scoring student."""
        top = get_top_student(self.students)
        self.assertIsNotNone(top)
        assert top is not None
        self.assertEqual(top["student_id"], "ST002")
        self.assertIsNone(get_top_student([]))


if __name__ == "__main__":
    unittest.main()