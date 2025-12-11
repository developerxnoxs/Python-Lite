# PyLite Example: Control Flow

# If-elif-else statement
let score = 85

if score >= 90 {
    print("Grade: A")
} elif score >= 80 {
    print("Grade: B")
} elif score >= 70 {
    print("Grade: C")
} elif score >= 60 {
    print("Grade: D")
} else {
    print("Grade: F")
}

# For loop with list
print("\nNumbers 1-5:")
for i in [1, 2, 3, 4, 5] {
    print(i)
}

# While loop
print("\nCountdown:")
let count = 5
while count > 0 {
    print(count)
    count -= 1
}
print("Blast off!")

# Nested loops with break
print("\nFinding first multiple of 7:")
for i in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] {
    if i % 7 == 0 {
        print("Found:", i)
        break
    }
}

# Loop with continue
print("\nEven numbers only:")
for i in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] {
    if i % 2 != 0 {
        continue
    }
    print(i)
}
