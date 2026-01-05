# Create a Dictionary
student = {
    "name": "Sahil",
    "age": 22,
    "course": "AI & DS"
}

print(student)

# Access Dictionary Values (Using Keys)
student = {"name": "Sahil", "age": 22}

print(student["name"])
print(student["age"])

# Add or Update Elements
student = {"name": "Sahil", "age": 22}

student["college"] = "Engineering College"
student["age"] = 23

print(student)

# Remove an Element
student = {"name": "Sahil", "age": 22}

student.pop("age")

print(student)

# Loop Through a Dictionar
student = {"name": "Sahil", "age": 22}

for key, value in student.items():
    print(key, ":", value)


# Dictionary Methods
student = {"name": "Sahil", "age": 22}

print(student.keys())
print(student.values())
print(student.items())

# Dictionary with Mixed Data Types
data = {
    "id": 101,
    "name": "Laptop",
    "price": 55000,
    "available": True
}
print(data)

# Nested Dictionary
student = {
    "name": "Sahil",
    "marks": {
        "math": 90,
        "ai": 95
    }
}
print(student["marks"]["ai"])

