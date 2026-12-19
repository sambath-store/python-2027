while True:
    print("\n=== SIMPLE CALCULATOR MENU ===")
    print("1. Add (+)")
    print("2. Subtract (-)")
    print("3. Multiply (*)")
    print("4. Divide (/)")
    print("5. Exit")

    choice = input("Choose an option (1-5): ").strip()

    if choice == "5":
        print("Exiting calculator. Goodbye!")
        break

    if choice not in {"1", "2", "3", "4"}:
        print("Invalid option! Please choose 1 to 5.")
        continue

    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Error: Please enter valid numbers only.")
        continue

    if choice == "1":
        print(f"Result: {num1} + {num2} = {num1 + num2}")
    elif choice == "2":
        print(f"Result: {num1} - {num2} = {num1 - num2}")
    elif choice == "3":
        print(f"Result: {num1} * {num2} = {num1 * num2}")
    elif choice == "4":
        if num2 == 0:
            print("Error: Cannot divide by zero!")
        else:
            print(f"Result: {num1} / {num2} = {num1 / num2:.2f}")