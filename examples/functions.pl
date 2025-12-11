# PyLite Example: Functions

# Simple function
fn greet(name) {
    print("Hello,", name)
}

# Function with return value
fn add(a, b) {
    return a + b
}

# Function with multiple operations
fn factorial(n) {
    if n <= 1 {
        return 1
    }
    return n * factorial(n - 1)
}

# Fibonacci function
fn fibonacci(n) {
    if n <= 0 {
        return 0
    }
    if n == 1 {
        return 1
    }
    return fibonacci(n - 1) + fibonacci(n - 2)
}

# Test the functions
greet("World")
print("2 + 3 =", add(2, 3))
print("5! =", factorial(5))
print("Fibonacci(10) =", fibonacci(10))
