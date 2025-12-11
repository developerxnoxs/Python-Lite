# PyLite Language Reference

Complete syntax and language reference for PyLite v2.0.0.

---

## Table of Contents

1. [Lexical Structure](#1-lexical-structure)
2. [Data Types](#2-data-types)
3. [Variables](#3-variables)
4. [Operators](#4-operators)
5. [Functions](#5-functions)
6. [Control Flow](#6-control-flow)
7. [Classes](#7-classes)
8. [Error Handling](#8-error-handling)
9. [Comprehensions](#9-comprehensions)
10. [Pattern Matching](#10-pattern-matching)
11. [Async Programming](#11-async-programming)
12. [Decorators](#12-decorators)
13. [Context Managers](#13-context-managers)
14. [Modules](#14-modules)
15. [Built-in Functions](#15-built-in-functions)

---

## 1. Lexical Structure

### 1.1 Comments

```pylite
# Single-line comment
let x = 10  # Inline comment
```

### 1.2 Identifiers

Identifiers must start with a letter or underscore, followed by letters, digits, or underscores.

```pylite
let myVariable = 1
let _private = 2
let user123 = 3
```

### 1.3 Keywords

Reserved keywords in PyLite:

| Category | Keywords |
|----------|----------|
| Variables | `let`, `const` |
| Functions | `fn`, `return`, `lambda`, `async`, `await` |
| Control | `if`, `elif`, `else`, `for`, `while`, `break`, `continue` |
| Classes | `class`, `new`, `self` |
| Logic | `and`, `or`, `not` |
| Values | `true`, `false`, `none` |
| Error | `try`, `except`, `finally`, `raise` |
| Pattern | `match`, `case`, `default` |
| Context | `with`, `as` |
| Import | `import`, `from` |
| Other | `in`, `print`, `range`, `len` |

### 1.4 Blocks

PyLite uses curly braces `{}` for code blocks instead of Python's indentation:

```pylite
fn example() {
    if true {
        print("Hello")
    }
}
```

### 1.5 Statements

Statements can be separated by newlines or semicolons:

```pylite
let x = 1
let y = 2

# Or on one line
let a = 1; let b = 2
```

---

## 2. Data Types

### 2.1 Numbers

```pylite
# Integers
let integer = 42
let negative = -17
let hex = 0xFF      # Not yet supported

# Floats
let pi = 3.14159
let scientific = 1.5e10
```

### 2.2 Strings

```pylite
# Single or double quotes
let single = 'Hello'
let double = "World"

# Escape sequences
let escaped = "Line1\nLine2\tTabbed"

# F-Strings (string interpolation)
let name = "PyLite"
let greeting = f"Hello, {name}!"
let math = f"2 + 2 = {2 + 2}"
let complex = f"Value: {calculate(x) * 2}"
```

### 2.3 Booleans

```pylite
let isActive = true
let isDone = false

# Note: PyLite uses lowercase true/false
# (transpiles to Python's True/False)
```

### 2.4 None

```pylite
let nothing = none
# Transpiles to Python's None
```

### 2.5 Lists

```pylite
let empty = []
let numbers = [1, 2, 3, 4, 5]
let mixed = [1, "two", true, none]
let nested = [[1, 2], [3, 4], [5, 6]]

# Access
print(numbers[0])    # 1
print(numbers[-1])   # 5

# Modification
numbers[0] = 10
```

### 2.6 Dictionaries

```pylite
let empty = {}
let person = {
    "name": "Alice",
    "age": 30,
    "active": true
}

# Access
print(person["name"])   # Alice

# Modification
person["email"] = "alice@example.com"
```

### 2.7 Sets

```pylite
# Set literal
let colors = {"red", "green", "blue"}

# Duplicate removal
let unique = {1, 2, 2, 3, 3, 3}  # {1, 2, 3}

# Note: Empty set requires special handling
# {} creates empty dict, not set
```

---

## 3. Variables

### 3.1 Mutable Variables (let)

```pylite
let x = 10
x = 20        # OK - can reassign
x += 5        # OK - compound assignment
```

### 3.2 Constants (const)

```pylite
const PI = 3.14159
const MAX = 100

# Note: const provides documentation intent
# (not enforced at runtime)
```

### 3.3 Assignment Operators

```pylite
let x = 10

x = 5      # Basic assignment
x += 3     # Addition assignment
x -= 2     # Subtraction assignment
x *= 4     # Multiplication assignment
x /= 2     # Division assignment
```

### 3.4 Walrus Operator

```pylite
# Assignment expression
if (n := len(data)) > 10 {
    print(f"Large list with {n} items")
}

# In while loops
while (line := read_line()) != "" {
    process(line)
}
```

---

## 4. Operators

### 4.1 Arithmetic Operators

| Operator | Description | Example |
|----------|-------------|---------|
| `+` | Addition | `5 + 3` = `8` |
| `-` | Subtraction | `5 - 3` = `2` |
| `*` | Multiplication | `5 * 3` = `15` |
| `/` | Division | `5 / 2` = `2.5` |
| `//` | Floor Division | `5 // 2` = `2` |
| `%` | Modulo | `5 % 3` = `2` |
| `**` | Power | `2 ** 3` = `8` |

### 4.2 Comparison Operators

| Operator | Description |
|----------|-------------|
| `==` | Equal |
| `!=` | Not equal |
| `<` | Less than |
| `>` | Greater than |
| `<=` | Less than or equal |
| `>=` | Greater than or equal |

### 4.3 Logical Operators

```pylite
# and - both must be true
let result = true and false  # false

# or - at least one true
let result = true or false   # true

# not - negation
let result = not true        # false
```

### 4.4 Membership Operator

```pylite
let list = [1, 2, 3]

if 2 in list {
    print("Found!")
}

if 5 not in list {
    print("Not found")
}
```

---

## 5. Functions

### 5.1 Basic Function Declaration

```pylite
fn functionName(param1, param2) {
    # Function body
    return result
}
```

### 5.2 Function with Default Parameters

```pylite
fn greet(name = "World", greeting = "Hello") {
    print(f"{greeting}, {name}!")
}

greet()                  # Hello, World!
greet("Alice")           # Hello, Alice!
greet("Bob", "Hi")       # Hi, Bob!
```

### 5.3 Function Call

```pylite
let result = add(5, 3)
greet("PyLite")
process_data()
```

### 5.4 Lambda Expressions

```pylite
# Basic lambda
let double = |x| x * 2
let add = |a, b| a + b

# No parameters
let get_pi = || 3.14159

# With default parameter
let power = |base, exp = 2| base ** exp

# Usage
print(double(5))      # 10
print(power(3))       # 9
print(power(3, 3))    # 27
```

### 5.5 Higher-Order Functions

```pylite
# Function as parameter
fn apply(func, value) {
    return func(value)
}

let result = apply(|x| x * 2, 5)  # 10

# Using with built-ins
let numbers = [1, 2, 3, 4, 5]
let doubled = list(map(|x| x * 2, numbers))
let evens = list(filter(|x| x % 2 == 0, numbers))
```

---

## 6. Control Flow

### 6.1 If-Elif-Else

```pylite
if condition1 {
    # Executes if condition1 is true
} elif condition2 {
    # Executes if condition1 is false and condition2 is true
} else {
    # Executes if all conditions are false
}

# Example
let score = 85
if score >= 90 {
    print("Grade: A")
} elif score >= 80 {
    print("Grade: B")
} elif score >= 70 {
    print("Grade: C")
} else {
    print("Grade: F")
}
```

### 6.2 Ternary Expression

```pylite
let result = value_if_true if condition else value_if_false

# Examples
let status = "adult" if age >= 18 else "minor"
let max_val = a if a > b else b
let sign = "positive" if n > 0 else "negative" if n < 0 else "zero"
```

### 6.3 For Loop

```pylite
# Iterate over collection
for item in collection {
    print(item)
}

# With range
for i in range(5) {
    print(i)  # 0, 1, 2, 3, 4
}

for i in range(1, 6) {
    print(i)  # 1, 2, 3, 4, 5
}

for i in range(0, 10, 2) {
    print(i)  # 0, 2, 4, 6, 8
}

# Iterate over dict
for key in dict {
    print(key, dict[key])
}
```

### 6.4 While Loop

```pylite
let count = 0
while count < 5 {
    print(count)
    count += 1
}
```

### 6.5 Break and Continue

```pylite
# Break - exit loop
for i in range(10) {
    if i == 5 {
        break
    }
    print(i)  # 0, 1, 2, 3, 4
}

# Continue - skip iteration
for i in range(5) {
    if i == 2 {
        continue
    }
    print(i)  # 0, 1, 3, 4
}
```

---

## 7. Classes

### 7.1 Class Declaration

```pylite
class ClassName {
    fn init(self, param1, param2) {
        self.attr1 = param1
        self.attr2 = param2
    }
    
    fn method(self) {
        return self.attr1
    }
}
```

### 7.2 Constructor (init)

```pylite
class Person {
    fn init(self, name, age) {
        self.name = name
        self.age = age
        self.created = true
    }
}

let person = new Person("Alice", 30)
```

### 7.3 Instance Creation

```pylite
# Using 'new' keyword
let obj = new ClassName(arg1, arg2)

# Accessing attributes
print(obj.name)

# Calling methods
obj.method()
```

### 7.4 Inheritance

```pylite
class Animal {
    fn init(self, name) {
        self.name = name
    }
    
    fn speak(self) {
        print(f"{self.name} makes a sound")
    }
}

# Dog inherits from Animal
class Dog : Animal {
    fn init(self, name, breed) {
        self.name = name
        self.breed = breed
    }
    
    fn speak(self) {
        print(f"{self.name} barks!")
    }
    
    fn fetch(self) {
        print(f"{self.name} fetches the ball")
    }
}

let dog = new Dog("Buddy", "Labrador")
dog.speak()   # Buddy barks!
dog.fetch()   # Buddy fetches the ball
```

### 7.5 Class with Decorators

```pylite
@dataclass
class Point {
    fn init(self, x, y) {
        self.x = x
        self.y = y
    }
}
```

---

## 8. Error Handling

### 8.1 Try-Except

```pylite
try {
    risky_operation()
} except {
    print("An error occurred")
}
```

### 8.2 Catching Specific Exceptions

```pylite
try {
    value = int(user_input)
} except ValueError as e {
    print(f"Invalid number: {e}")
}
```

### 8.3 Multiple Exception Handlers

```pylite
try {
    result = risky_calculation()
} except ValueError as e {
    print(f"Value error: {e}")
} except TypeError as e {
    print(f"Type error: {e}")
} except ZeroDivisionError as e {
    print("Cannot divide by zero")
} except {
    print("Unknown error occurred")
}
```

### 8.4 Try-Except-Finally

```pylite
try {
    file = open("data.txt")
    process(file)
} except {
    print("Error reading file")
} finally {
    print("Cleanup completed")
}
```

### 8.5 Raise Statement

```pylite
fn validate(value) {
    if value < 0 {
        raise ValueError("Value must be positive")
    }
    return value
}

try {
    validate(-5)
} except ValueError as e {
    print(e)
}
```

---

## 9. Comprehensions

### 9.1 List Comprehension

```pylite
# Basic
let squares = [x ** 2 for x in range(10)]
# [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

# With condition
let evens = [x for x in range(20) if x % 2 == 0]
# [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# With transformation and condition
let result = [x * 2 for x in numbers if x > 0]
```

### 9.2 Dictionary Comprehension

```pylite
# Basic
let squares = {x: x ** 2 for x in range(5)}
# {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}

# From list
let words = ["hello", "world", "python"]
let lengths = {word: len(word) for word in words}
# {"hello": 5, "world": 5, "python": 6}

# With condition
let even_squares = {x: x ** 2 for x in range(10) if x % 2 == 0}
```

### 9.3 Set Comprehension

```pylite
# Basic
let squares = {x ** 2 for x in range(10)}
# {0, 1, 4, 9, 16, 25, 36, 49, 64, 81}

# Removes duplicates automatically
let unique = {x % 3 for x in range(10)}
# {0, 1, 2}

# With condition
let even_squares = {x ** 2 for x in range(10) if x % 2 == 0}
```

---

## 10. Pattern Matching

### 10.1 Basic Match

```pylite
match value {
    case 1 {
        print("One")
    }
    case 2 {
        print("Two")
    }
    case 3 {
        print("Three")
    }
}
```

### 10.2 Match with Default

```pylite
match command {
    case "start" {
        start_server()
    }
    case "stop" {
        stop_server()
    }
    default {
        print("Unknown command")
    }
}
```

### 10.3 Match with Guards

```pylite
match value {
    case x if x > 100 {
        print("Large number")
    }
    case x if x > 0 {
        print("Positive number")
    }
    case x if x < 0 {
        print("Negative number")
    }
    default {
        print("Zero")
    }
}
```

### 10.4 Match with Variables

```pylite
match point {
    case (0, 0) {
        print("Origin")
    }
    case (x, 0) {
        print(f"On X-axis at {x}")
    }
    case (0, y) {
        print(f"On Y-axis at {y}")
    }
    case (x, y) {
        print(f"Point at ({x}, {y})")
    }
}
```

---

## 11. Async Programming

### 11.1 Async Function Declaration

```pylite
async fn fetch_data(url) {
    let response = await http_get(url)
    return await response.json()
}
```

### 11.2 Await Expression

```pylite
async fn main() {
    # Await a single async call
    let data = await fetch_data("https://api.example.com")
    
    # Multiple awaits
    let user = await get_user(1)
    let posts = await get_posts(user.id)
    
    print(user, posts)
}
```

### 11.3 Async With Statement

```pylite
async fn read_file() {
    async with aiofiles.open("file.txt") as f {
        let content = await f.read()
        return content
    }
}
```

---

## 12. Decorators

### 12.1 Basic Decorator

```pylite
@decorator_name
fn my_function() {
    return "Hello"
}
```

### 12.2 Decorator with Arguments

```pylite
@cache(maxsize=100)
fn expensive_calculation(n) {
    return n ** 2
}
```

### 12.3 Multiple Decorators

```pylite
@decorator1
@decorator2
@decorator3
fn my_function() {
    pass
}
```

### 12.4 Class Decorator

```pylite
@dataclass
class Point {
    fn init(self, x, y) {
        self.x = x
        self.y = y
    }
}

@singleton
class Database {
    fn init(self) {
        self.connection = none
    }
}
```

---

## 13. Context Managers

### 13.1 Basic With Statement

```pylite
with open("file.txt") as f {
    let content = f.read()
    print(content)
}
```

### 13.2 Multiple Context Managers

```pylite
with open("input.txt") as infile, open("output.txt", "w") as outfile {
    let content = infile.read()
    outfile.write(content)
}
```

### 13.3 Without Alias

```pylite
with lock {
    # Critical section
    update_shared_resource()
}
```

---

## 14. Modules

### 14.1 Import Statement

```pylite
import os
import json
import math
```

### 14.2 Import with Alias

```pylite
import numpy as np
import pandas as pd
```

### 14.3 From Import

```pylite
from os import path
from math import sqrt, pi
from collections import defaultdict
```

---

## 15. Built-in Functions

PyLite provides access to Python's built-in functions in a safe sandbox:

### Available Built-ins

| Function | Description |
|----------|-------------|
| `print(...)` | Output to console |
| `len(x)` | Length of collection |
| `range(...)` | Generate number sequence |
| `str(x)` | Convert to string |
| `int(x)` | Convert to integer |
| `float(x)` | Convert to float |
| `bool(x)` | Convert to boolean |
| `list(x)` | Convert to list |
| `dict(x)` | Convert to dictionary |
| `set(x)` | Convert to set |
| `tuple(x)` | Convert to tuple |
| `abs(x)` | Absolute value |
| `min(...)` | Minimum value |
| `max(...)` | Maximum value |
| `sum(x)` | Sum of elements |
| `sorted(x)` | Sorted copy |
| `reversed(x)` | Reversed iterator |
| `enumerate(x)` | Index-value pairs |
| `zip(...)` | Combine iterables |
| `map(f, x)` | Apply function to elements |
| `filter(f, x)` | Filter elements |
| `type(x)` | Get type of object |
| `isinstance(x, t)` | Type check |
| `hasattr(x, n)` | Check attribute |
| `getattr(x, n)` | Get attribute |
| `setattr(x, n, v)` | Set attribute |

### Restricted Built-ins (Not Available)

For security, these are blocked:

- `eval()`
- `exec()`
- `open()`
- `__import__()`
- `compile()`
- `globals()`
- `locals()`

---

## Slice Expressions

### Basic Slicing

```pylite
let items = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Start:End
print(items[0:5])    # [0, 1, 2, 3, 4]
print(items[3:7])    # [3, 4, 5, 6]

# From start
print(items[:5])     # [0, 1, 2, 3, 4]

# To end
print(items[5:])     # [5, 6, 7, 8, 9]

# Negative indices
print(items[-3:])    # [7, 8, 9]
print(items[:-3])    # [0, 1, 2, 3, 4, 5, 6]
```

### Step Slicing

```pylite
let items = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# Every 2nd element
print(items[::2])    # [0, 2, 4, 6, 8]

# Every 3rd element
print(items[::3])    # [0, 3, 6, 9]

# Reverse
print(items[::-1])   # [9, 8, 7, 6, 5, 4, 3, 2, 1, 0]

# Reverse every 2nd
print(items[::-2])   # [9, 7, 5, 3, 1]
```

---

## Comparison: PyLite vs Python

| Feature | PyLite | Python |
|---------|--------|--------|
| Blocks | `{ }` | Indentation |
| Variables | `let x = 1` | `x = 1` |
| Constants | `const PI = 3.14` | `PI = 3.14` (convention) |
| Functions | `fn name() { }` | `def name():` |
| Lambda | `\|x\| x * 2` | `lambda x: x * 2` |
| Boolean | `true`, `false` | `True`, `False` |
| Null | `none` | `None` |
| Instance | `new Class()` | `Class()` |
| Constructor | `fn init(self)` | `def __init__(self):` |
| Inheritance | `class A : B { }` | `class A(B):` |

---

<p align="center">
This reference is for PyLite v2.0.0
</p>
