# PyLite New Features Demo
# This file demonstrates all new language features

print("=== PyLite Extended Features Demo ===\n")

# ============================
# 1. F-Strings (String Interpolation)
# ============================
print("=== 1. F-Strings ===")

let name = "PyLite"
let version = 2.0
let message = f"Welcome to {name} version {version}!"
print(message)

let x = 10
let y = 20
print(f"The sum of {x} and {y} is {x + y}")

# ============================
# 2. Default Parameters
# ============================
print("\n=== 2. Default Parameters ===")

fn greet(name = "World", greeting = "Hello") {
    print(f"{greeting}, {name}!")
}

greet()
greet("PyLite")
greet("User", "Hi")

fn calculate(a, b, operation = "add") {
    if operation == "add" {
        return a + b
    } elif operation == "sub" {
        return a - b
    } elif operation == "mul" {
        return a * b
    } else {
        return a / b
    }
}

print(f"5 + 3 = {calculate(5, 3)}")
print(f"5 - 3 = {calculate(5, 3, 'sub')}")
print(f"5 * 3 = {calculate(5, 3, 'mul')}")

# ============================
# 3. Set Literals
# ============================
print("\n=== 3. Set Literals ===")

let fruits = {"apple", "banana", "cherry", "apple"}
print("Unique fruits:", fruits)

let numbers = {1, 2, 3, 4, 5}
print("Number set:", numbers)

# ============================
# 4. Set Comprehensions
# ============================
print("\n=== 4. Set Comprehensions ===")

let squares_set = {x ** 2 for x in [1, 2, 3, 4, 5]}
print("Squares set:", squares_set)

let even_set = {x for x in range(10) if x % 2 == 0}
print("Even numbers set:", even_set)

# ============================
# 5. Dict Comprehensions
# ============================
print("\n=== 5. Dict Comprehensions ===")

let squares_dict = {x: x ** 2 for x in [1, 2, 3, 4, 5]}
print("Squares dict:", squares_dict)

let words = ["hello", "world", "python"]
let word_lengths = {word: len(word) for word in words}
print("Word lengths:", word_lengths)

# ============================
# 6. Slice Expressions
# ============================
print("\n=== 6. Slice Expressions ===")

let items = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print("Original list:", items)
print("First 5:", items[0:5])
print("Last 5:", items[5:])
print("Middle:", items[2:7])
print("Every 2nd:", items[::2])
print("Reversed:", items[::-1])

let text = "Hello, World!"
print("Text slice:", text[0:5])

# ============================
# 7. Decorators
# ============================
print("\n=== 7. Decorators ===")

fn make_bold(func) {
    fn wrapper() {
        return f"<b>{func()}</b>"
    }
    return wrapper
}

@make_bold
fn get_title() {
    return "PyLite Rocks!"
}

print("Decorated result:", get_title())

# ============================
# 8. Match/Case (Pattern Matching)
# ============================
print("\n=== 8. Match/Case Statement ===")

fn describe_number(n) {
    match n {
        case 0 {
            print("Zero")
        }
        case 1 {
            print("One")
        }
        case 2 {
            print("Two")
        }
        default {
            print(f"Other number: {n}")
        }
    }
}

describe_number(0)
describe_number(1)
describe_number(5)

fn http_status(code) {
    match code {
        case 200 {
            return "OK"
        }
        case 404 {
            return "Not Found"
        }
        case 500 {
            return "Server Error"
        }
        default {
            return "Unknown"
        }
    }
}

print(f"Status 200: {http_status(200)}")
print(f"Status 404: {http_status(404)}")
print(f"Status 999: {http_status(999)}")

# ============================
# 9. With Statement
# ============================
print("\n=== 9. With Statement ===")

class MockFile {
    fn init(self, name) {
        self.name = name
        self.content = ""
    }
    
    fn __enter__(self) {
        print(f"Opening {self.name}")
        return self
    }
    
    fn __exit__(self, exc_type, exc_val, exc_tb) {
        print(f"Closing {self.name}")
        return false
    }
    
    fn write(self, data) {
        self.content = self.content + data
        print(f"Writing: {data}")
    }
    
    fn read(self) {
        return self.content
    }
}

with MockFile("test.txt") as file {
    file.write("Hello, ")
    file.write("PyLite!")
}

# ============================
# 10. Multiple Except Handlers
# ============================
print("\n=== 10. Multiple Except Handlers ===")

fn safe_operation(value) {
    try {
        if value == "zero" {
            let x = 1 / 0
        } elif value == "type" {
            let x = "string" + 123
        } elif value == "key" {
            let d = {}
            let x = d["missing"]
        } else {
            return f"Success with {value}"
        }
    } except ZeroDivisionError as e {
        return "Caught division by zero!"
    } except TypeError as e {
        return "Caught type error!"
    } except KeyError as e {
        return "Caught key error!"
    } except {
        return "Caught unknown error!"
    }
}

print(safe_operation("normal"))
print(safe_operation("zero"))
print(safe_operation("type"))

# ============================
# 11. Lambda with Default Parameters
# ============================
print("\n=== 11. Lambda with Defaults ===")

let power = |base, exp = 2| base ** exp
print(f"2^2 = {power(2)}")
print(f"2^3 = {power(2, 3)}")

let greet_lambda = |name = 'Guest'| f"Hello, {name}!"
print(greet_lambda())
print(greet_lambda("Alice"))

# ============================
# 12. Async/Await (Syntax Only)
# ============================
print("\n=== 12. Async/Await Syntax ===")

async fn fetch_data(url) {
    print(f"Fetching {url}...")
    return f"Data from {url}"
}

print("Async function defined (requires asyncio to run)")

# ============================
# 13. Walrus Operator
# ============================
print("\n=== 13. Walrus Operator ===")

let data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

if (n := len(data)) > 5 {
    print(f"List has {n} items (more than 5)")
}

# ============================
# Final Summary
# ============================
print("\n=== Summary ===")
print("All new features demonstrated:")
print("1. F-Strings")
print("2. Default Parameters")
print("3. Set Literals")
print("4. Set Comprehensions")
print("5. Dict Comprehensions")
print("6. Slice Expressions")
print("7. Decorators")
print("8. Match/Case")
print("9. With Statement")
print("10. Multiple Except Handlers")
print("11. Lambda with Defaults")
print("12. Async/Await")
print("13. Walrus Operator")

print("\n=== Demo Complete ===")
