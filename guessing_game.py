import random

secret_number = random.randint(1, 20)
attempts = 0

print("=== Number Guessing Game (1 - 20) ===")
print("Type 'exit' anytime to quit.\n")

while True:
    guess_input = input("Guess the number: ").strip()

    if guess_input.lower() == "exit":
        print(f"Game over! The secret number was {secret_number}.")
        break

    if not guess_input.isdigit():
        print("Invalid input! Please enter a number between 1 and 20.\n")
        continue

    guess = int(guess_input)
    attempts += 1

    if guess < secret_number:
        print("Too low! Try again.\n")
    elif guess > secret_number:
        print("Too high! Try again.\n")
    else:
        print(f"Correct! You guessed it in {attempts} attempts.")
        break