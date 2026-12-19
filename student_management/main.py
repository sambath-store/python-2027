"""Command Line Interface (CLI) for the Student Management System."""

from student import Student, VALID_GENDERS
from student_manager import StudentManager


def display_menu() -> None:
    """Print the main menu options."""
    print("\n=== Student Management System ===")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student by ID")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Calculate Average Score")
    print("7. Save to JSON")
    print("8. Load from JSON")
    print("0. Exit")


def handle_add(manager: StudentManager) -> None:
    """Prompt user for details and add a new student."""
    student_id = input("Enter Student ID: ").strip()
    name = input("Enter Name: ").strip()
    gender = input(f"Enter Gender {VALID_GENDERS}: ").strip().capitalize()
    try:
        score = float(input("Enter Score (0-100): ").strip())
        student = Student(student_id, name, gender, score)
        manager.add_student(student)
        print("Student added successfully.")
    except ValueError as err:
        print(f"Error: {err}")


def handle_display(manager: StudentManager) -> None:
    """Display all stored students."""
    students = manager.get_all_students()
    if not students:
        print("No students found.")
        return

    print("\n--- Student List ---")
    for student in students:
        print(
            f"ID: {student.student_id} | Name: {student.name} | "
            f"Gender: {student.gender} | Score: {student.score:.2f}"
        )


def handle_search(manager: StudentManager) -> None:
    """Search and display a student by ID."""
    student_id = input("Enter Student ID to search: ").strip()
    student = manager.search_student(student_id)
    if student is None:
        print(f"Student ID '{student_id}' not found.")
    else:
        print(
            f"Found -> ID: {student.student_id}, Name: {student.name}, "
            f"Gender: {student.gender}, Score: {student.score:.2f}"
        )


def handle_update(manager: StudentManager) -> None:
    """Update an existing student's information."""
    student_id = input("Enter Student ID to update: ").strip()
    if manager.search_student(student_id) is None:
        print(f"Student ID '{student_id}' not found.")
        return

    name_input = input("New Name (leave blank to keep): ").strip()
    gender_input = input(f"New Gender {VALID_GENDERS} (leave blank to keep): ").strip()
    score_input = input("New Score 0-100 (leave blank to keep): ").strip()

    try:
        name = name_input if name_input else None
        gender = gender_input.capitalize() if gender_input else None
        score = float(score_input) if score_input else None
        manager.update_student(student_id, name=name, gender=gender, score=score)
        print("Student updated successfully.")
    except ValueError as err:
        print(f"Error: {err}")


def handle_delete(manager: StudentManager) -> None:
    """Delete a student by ID."""
    student_id = input("Enter Student ID to delete: ").strip()
    if manager.delete_student(student_id):
        print("Student deleted successfully.")
    else:
        print(f"Student ID '{student_id}' not found.")


def main() -> None:
    """Run the main CLI loop."""
    manager = StudentManager("students.json")
    try:
        manager.load_from_json()
    except (OSError, ValueError) as err:
        print(f"Warning: Could not load existing data ({err}).")

    while True:
        display_menu()
        choice = input("Select an option: ").strip()

        if choice == "1":
            handle_add(manager)
        elif choice == "2":
            handle_display(manager)
        elif choice == "3":
            handle_search(manager)
        elif choice == "4":
            handle_update(manager)
        elif choice == "5":
            handle_delete(manager)
        elif choice == "6":
            avg = manager.calculate_average()
            print(f"Average Score: {avg:.2f}")
        elif choice == "7":
            try:
                manager.save_to_json()
                print("Data saved to students.json.")
            except OSError as err:
                print(f"Error saving file: {err}")
        elif choice == "8":
            try:
                manager.load_from_json()
                print("Data loaded from students.json.")
            except (OSError, ValueError) as err:
                print(f"Error loading file: {err}")
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()