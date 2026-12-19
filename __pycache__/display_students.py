def display_students(students: dict) -> None:
    if not students:
        print("No students found.")
        return
    print("\n--- Student List ---")
    for sid, info in students.items():
        print(f"ID: {sid} | Name: {info['name']} | Major: {info['major']} | Score: {info['score']}")


def search_student(students: dict, student_id: str) -> None:
    if student_id in students:
        info = students[student_id]
        print(f"Found -> ID: {student_id}, Name: {info['name']}, Major: {info['major']}, Score: {info['score']}")
    else:
        print(f"Student ID '{student_id}' not found.")


def main() -> None:
    students = {
        "S001": {"name": "Dara", "major": "IT", "score": 85.0},
        "S002": {"name": "Bopha", "major": "CS", "score": 90.0},
        "S003": {"name": "Vuthy", "major": "IT", "score": 78.5},
    }

    unique_ids = set(students.keys())
    print(f"Unique student IDs: {unique_ids}")

    while True:
        print("\n=== STUDENT MANAGEMENT ===")
        print("1. Add Student")
        print("2. Search Student")
        print("3. Display All Students")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                sid = input("Enter Student ID: ").strip().upper()
                if sid in students:
                    print("Error: Student ID already exists.")
                    continue
                name = input("Enter Name: ").strip()
                major = input("Enter Major: ").strip()
                score = float(input("Enter Score: "))
                students[sid] = {"name": name, "major": major, "score": score}
                print("Student added successfully!")
            except ValueError:
                print("Error: Score must be a number.")

        elif choice == "2":
            student_id = input("Enter Student ID: ").strip().upper()
            search_student(students, student_id)

        elif choice == "3":
            display_students(students)

        elif choice == "4":
            print("Program terminated.")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()