student = {
    "id": "S001",
    "name": "Dara",
    "major": "IT",
    "score": 85,
}

# Access
print(student.get("name"))

# Get all keys
print(student.keys())

# Get all values
print(student.values())

# Get all key-value pairs
print(student.items())

# Update
student.update({"score": 90})

print(student["score"])