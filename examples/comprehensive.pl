# PyLite Comprehensive Example
# Demonstrating all language features

# ============================
# 1. Variables and Constants
# ============================
let message = "PyLite Demo"
let counter = 0
const MAX_VALUE = 100
const PI = 3.14159

print("=== PyLite Comprehensive Demo ===")
print(message)
print("")

# ============================
# 2. Arithmetic Operations
# ============================
let a = 10
let b = 3

print("=== Arithmetic ===")
print("a =", a, ", b =", b)
print("a + b =", a + b)
print("a - b =", a - b)
print("a * b =", a * b)
print("a / b =", a / b)
print("a % b =", a % b)
print("a ** b =", a ** b)
print("a // b =", a // b)
print("")

# ============================
# 3. Comparison and Logic
# ============================
print("=== Comparisons ===")
print("10 > 5:", 10 > 5)
print("10 < 5:", 10 < 5)
print("10 == 10:", 10 == 10)
print("10 != 5:", 10 != 5)
print("true and false:", true and false)
print("true or false:", true or false)
print("not false:", not false)
print("")

# ============================
# 4. Functions
# ============================
fn square(x) {
    return x * x
}

fn is_even(n) {
    return n % 2 == 0
}

fn sum_list(items) {
    let total = 0
    for item in items {
        total += item
    }
    return total
}

print("=== Functions ===")
print("square(5) =", square(5))
print("is_even(4) =", is_even(4))
print("is_even(7) =", is_even(7))
print("sum_list([1,2,3,4,5]) =", sum_list([1, 2, 3, 4, 5]))
print("")

# ============================
# 5. Control Flow
# ============================
print("=== Control Flow ===")

let grade = 85
if grade >= 90 {
    print("Excellent!")
} elif grade >= 80 {
    print("Good job!")
} elif grade >= 70 {
    print("Keep trying!")
} else {
    print("Need improvement")
}

# For loop
print("\nSquares 1-5:")
for i in [1, 2, 3, 4, 5] {
    print(i, "^2 =", square(i))
}

# While loop with break
print("\nFirst number > 50:")
let nums = [10, 25, 40, 55, 70, 85]
for n in nums {
    if n > 50 {
        print("Found:", n)
        break
    }
}
print("")

# ============================
# 6. Data Structures
# ============================
print("=== Data Structures ===")

let colors = ["red", "green", "blue"]
print("Colors:", colors)
print("First:", colors[0])

let config = {
    "debug": true,
    "version": "1.0",
    "port": 8080
}
print("Config version:", config["version"])
print("")

# ============================
# 7. Classes
# ============================
print("=== Classes ===")

class Counter {
    fn init(self, start) {
        self.value = start
    }
    
    fn increment(self) {
        self.value += 1
        return self.value
    }
    
    fn decrement(self) {
        self.value -= 1
        return self.value
    }
    
    fn get(self) {
        return self.value
    }
}

let counter = new Counter(10)
print("Initial:", counter.get())
print("After increment:", counter.increment())
print("After increment:", counter.increment())
print("After decrement:", counter.decrement())

print("")
print("=== Demo Complete ===")
