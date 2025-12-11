# PyLite Example: Data Structures

# Lists
let fruits = ["apple", "banana", "cherry", "date"]
print("Fruits:", fruits)
print("First fruit:", fruits[0])
print("Last fruit:", fruits[3])

# Iterating over list
print("\nAll fruits:")
for fruit in fruits {
    print(" -", fruit)
}

# Dictionaries
let person = {
    "name": "Alice",
    "age": 30,
    "city": "Wonderland"
}

print("\nPerson info:")
print("Name:", person["name"])
print("Age:", person["age"])
print("City:", person["city"])

# Nested structures
let students = [
    {"name": "Alice", "score": 95},
    {"name": "Bob", "score": 87},
    {"name": "Charlie", "score": 92}
]

print("\nStudent scores:")
for student in students {
    print(student["name"], ":", student["score"])
}

# Operations
let numbers = [10, 20, 30, 40, 50]
let total = 0
for num in numbers {
    total += num
}
print("\nSum of numbers:", total)
print("Average:", total / 5)
