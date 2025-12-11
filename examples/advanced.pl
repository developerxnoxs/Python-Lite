# PyLite Advanced Features Example

# ============================
# 1. Lambda Expressions
# ============================
print("=== Lambda Expressions ===")

let double = |x| x * 2
let add = |a, b| a + b

print("double(5) =", double(5))
print("add(3, 4) =", add(3, 4))

let numbers = [1, 2, 3, 4, 5]
let doubled = []
for n in numbers {
    doubled = doubled + [double(n)]
}
print("Doubled list:", doubled)

# ============================
# 2. List Comprehensions
# ============================
print("\n=== List Comprehensions ===")

let squares = [x ** 2 for x in [1, 2, 3, 4, 5]]
print("Squares:", squares)

let evens = [x for x in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] if x % 2 == 0]
print("Even numbers:", evens)

let names = ["alice", "bob", "charlie"]
let upper_names = [name for name in names]
print("Names:", upper_names)

# ============================
# 3. Ternary Expressions
# ============================
print("\n=== Ternary Expressions ===")

let age = 20
let status = "adult" if age >= 18 else "minor"
print("Age:", age, "Status:", status)

let score = 75
let grade = "Pass" if score >= 60 else "Fail"
print("Score:", score, "Grade:", grade)

# ============================
# 4. Try-Except-Finally
# ============================
print("\n=== Try-Except-Finally ===")

fn safe_divide(a, b) {
    try {
        let result = a / b
        return result
    } except {
        print("Error: Division by zero!")
        return 0
    }
}

print("10 / 2 =", safe_divide(10, 2))
print("10 / 0 =", safe_divide(10, 0))

# ============================
# 5. Range Function
# ============================
print("\n=== Range Function ===")

print("Numbers 0-4:")
for i in range(5) {
    print(i)
}

print("\nNumbers 2-6:")
for i in range(2, 7) {
    print(i)
}

# ============================
# 6. Complex Example
# ============================
print("\n=== Complex Example ===")

class Calculator {
    fn init(self) {
        self.history = []
    }
    
    fn add(self, a, b) {
        let result = a + b
        return result
    }
    
    fn safe_divide(self, a, b) {
        try {
            return a / b
        } except {
            return "Error"
        }
    }
}

let calc = new Calculator()
print("5 + 3 =", calc.add(5, 3))
print("10 / 2 =", calc.safe_divide(10, 2))
print("10 / 0 =", calc.safe_divide(10, 0))

print("\n=== Demo Complete ===")
