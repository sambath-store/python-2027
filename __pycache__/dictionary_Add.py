student = {
    "id": "S001",
    "name": "Dara",
    "score": 80,
}

# Add new item
student["major"] = "IT"

# Update existing value
student["score"] = 90

# Remove item
removed_score = student.pop("score")

print(student)
print("Removed score:", removed_score)