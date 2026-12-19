def show_all_records(records: dict) -> None:
    if len(records) == 0:
        print("No student records available.")
        return

    print("\n================ STUDENT LIST ================")
    for code, details in records.items():
        full_name, department, grade = details
        print(f"[{code}] Name: {full_name:<12} | Dept: {department:<6} | Score: {grade}")
    print("==============================================")


def find_record(records: dict, target_code: str) -> None:
    details = records.get(target_code)
    if details is not None:
        full_name, department, grade = details
        print(f"Record Found -> ID: {target_code}, Name: {full_name}, Dept: {department}, Score: {grade}")
    else:
        print(f"Sorry, ID '{target_code}' does not exist in the system.")


def insert_record(records: dict) -> None:
    code = input("New Student Code (e.g., ST04): ").strip().upper()
    if code in records:
        print("Warning: This student code is already registered.")
        return

    full_name = input("Full Name: ").strip()
    department = input("Department (e.g., IT, CS): ").strip().upper()

    try:
        grade = float(input("Exam Score: "))
        if grade < 0 or grade > 100:
            print("Error: Score must be between 0 and 100.")
            return
        records[code] = (full_name, department, grade)
        print(f"Successfully registered {full_name} ({code}).")
    except ValueError:
        print("Invalid input: Please enter a numeric value for the score.")


def run_app() -> None:
    # Dictionary storing student_code -> (full_name, department, grade)
    student_records = {
        "ST01": ("Sokha", "IT", 88.0),
        "ST02": ("Chantha", "CS", 92.5),
        "ST03": ("Rathana", "SE", 79.0),
    }

    registered_codes = set(student_records.keys())
    print(f"Registered Codes: {registered_codes}")

    while True:
        print("\n*** STUDENT RECORD SYSTEM ***")
        print("[1] Register New Student")
        print("[2] Find Student by Code")
        print("[3] View All Students")
        print("[4] Quit")

        option = input("Select menu (1-4): ").strip()

        if option == "1":
            insert_record(student_records)
        elif option == "2":
            code_query = input("Enter Student Code to search: ").strip().upper()
            find_record(student_records, code_query)
        elif option == "3":
            show_all_records(student_records)
        elif option == "4":
            print("Closing system. Goodbye!")
            break
        else:
            print("Unknown option. Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    run_app()