from datetime import date
current_year = date.today().year

name = input("Enter your name: ")
birth_year = int(input("Enter birth year: "))
#current_year = 2026
age = current_year - birth_year

print(f"Name: {name}")
print(f"Age: {age}")