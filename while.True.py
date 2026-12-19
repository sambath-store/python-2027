while True:
    command = input("Enter 'exit' to quit: ")

    if command.lower() == "exit":
        print("Program ended.")
        break

    print(f"You entered: {command}")