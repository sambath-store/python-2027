"""Unit tests for Student and StudentManager."""

import tempfile
import unittest
from pathlib import Path
from student import Student
from student_manager import StudentManager


class TestStudentManagement(unittest.TestCase):
    """Test cases for Student Management System."""

    def setUp(self) -> None:
        """Create a temporary JSON file and StudentManager for each test."""
        self.temp_dir = tempfile.TemporaryDirectory()
        self.json_path = Path(self.temp_dir.name) / "test_students.json"
        self.manager = StudentManager(str(self.json_path))
        self.student1 = Student("ST001", "Dara", "Male", 85.5)
        self.student2 = Student("ST002", "Bopha", "Female", 94.5)

    def tearDown(self) -> None:
        """Clean up temporary files."""
        self.temp_dir.cleanup()

    def test_add_and_search_student(self) -> None:
        """Test adding and searching a student by ID."""
        self.manager.add_student(self.student1)
        found = self.manager.search_student("ST001")
        self.assertIsNotNone(found)
        assert found is not None
        self.assertEqual(found.name, "Dara")

    def test_update_and_delete_student(self) -> None:
        """Test updating and deleting a student."""
        self.manager.add_student(self.student1)
        updated = self.manager.update_student("ST001", score=90.0)
        self.assertTrue(updated)
        found = self.manager.search_student("ST001")
        assert found is not None
        self.assertEqual(found.score, 90.0)

        deleted = self.manager.delete_student("ST001")
        self.assertTrue(deleted)
        self.assertIsNone(self.manager.search_student("ST001"))

    def test_calculate_average(self) -> None:
        """Test average score calculation."""
        self.manager.add_student(self.student1)
        self.manager.add_student(self.student2)
        self.assertAlmostEqual(self.manager.calculate_average(), 90.0)

    def test_save_and_load_json(self) -> None:
        """Test saving to and loading from JSON file."""
        self.manager.add_student(self.student1)
        self.manager.save_to_json()

        new_manager = StudentManager(str(self.json_path))
        new_manager.load_from_json()
        self.assertEqual(len(new_manager.get_all_students()), 1)
        self.assertEqual(new_manager.get_all_students()[0].student_id, "ST001")

    def test_invalid_gender_or_score(self) -> None:
        """Test validation rejects invalid gender or out-of-range score."""
        with self.assertRaises(ValueError):
            Student("ST003", "Vuthy", "Unknown", 80.0)
        with self.assertRaises(ValueError):
            Student("ST004", "Sokha", "Male", 150.0)


if __name__ == "__main__":
    unittest.main()