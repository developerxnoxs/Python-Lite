# PyLite Transpiler

<p align="center">
  <strong>A simplified programming language that transpiles to Python</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-2.0.0-blue.svg" alt="Version">
  <img src="https://img.shields.io/badge/python-3.8+-green.svg" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-orange.svg" alt="License">
</p>

---

## What is PyLite?

PyLite is a new programming language that compiles (transpiles) to Python. The concept is similar to TypeScript compiling to JavaScript using `tsc`. The goal is to make it easier for developers to write Python code with a more efficient and readable syntax.

### Key Features

- **Curly Brace Syntax** - Use `{}` instead of indentation
- **Modern Variable Declaration** - `let` and `const` keywords
- **Arrow Functions & Lambdas** - Clean function syntax with `|x| x * 2`
- **F-Strings Support** - String interpolation with `f"Hello {name}!"`
- **Pattern Matching** - `match/case` statements
- **Decorators** - Full decorator support
- **Async/Await** - Asynchronous programming support
- **Classes & Inheritance** - OOP with `new` keyword
- **Comprehensions** - List, dict, and set comprehensions
- **And much more!**

---

## Table of Contents

- [Installation](#installation)
- [Quick Start](#quick-start)
- [CLI Usage](#cli-usage)
- [Language Syntax](#language-syntax)
- [Examples](#examples)
- [Documentation](#documentation)
- [Contributing](#contributing)
- [License](#license)

---

## Installation

### Requirements

- Python 3.8 or higher

### From Source

```bash
# Clone the repository
git clone https://github.com/yourusername/pylite.git
cd pylite

# Install in development mode
pip install -e .
```

### Quick Install

```bash
# Simply run with Python
python main.py --help
```

---

## Quick Start

### 1. Create Your First PyLite File

Create a file called `hello.pl`:

```pylite
# hello.pl - My first PyLite program

let name = "World"
print(f"Hello, {name}!")

# Define a function
fn greet(person) {
    return f"Welcome, {person}!"
}

let message = greet("Developer")
print(message)
```

### 2. Transpile and Run

```bash
# Transpile to Python and run
python main.py hello.pl -r

# Or just transpile to see the Python output
python main.py hello.pl
```

### 3. Output

```
Hello, World!
Welcome, Developer!
```

---

## CLI Usage

PyLite provides a powerful command-line interface:

```bash
# Basic transpilation (outputs to stdout)
python main.py input.pl

# Save to file
python main.py input.pl -o output.py

# Transpile and run immediately
python main.py input.pl -r

# Debug mode (shows tokens and AST)
python main.py input.pl -d

# Interactive REPL mode
python main.py --repl

# Execute code directly
python main.py -c "let x = 10; print(x * 2)"

# Watch mode (auto-recompile on file changes)
python main.py input.pl -w
```

### CLI Options

| Option | Description |
|--------|-------------|
| `input` | Input PyLite file (.pl or .pylite) |
| `-o, --output` | Output Python file |
| `-r, --run` | Run after transpiling |
| `-d, --debug` | Show tokens and AST |
| `--repl` | Start interactive mode |
| `-c, --code` | Execute code string |
| `-w, --watch` | Watch for file changes |

---

## Language Syntax

### Variable Declaration

```pylite
# Mutable variable
let x = 10
let name = "PyLite"

# Constant (immutable)
const PI = 3.14159
const MAX_SIZE = 100
```

### Functions

```pylite
# Basic function
fn add(a, b) {
    return a + b
}

# Function with default parameters
fn greet(name = "World", greeting = "Hello") {
    print(f"{greeting}, {name}!")
}

greet()              # Hello, World!
greet("Developer")   # Hello, Developer!
```

### Lambda Expressions

```pylite
# Simple lambda
let double = |x| x * 2
let add = |a, b| a + b

# Lambda with default parameters
let power = |base, exp = 2| base ** exp

print(double(5))     # 10
print(power(3))      # 9
print(power(3, 3))   # 27
```

### Control Flow

```pylite
# If-elif-else
if score >= 90 {
    print("A")
} elif score >= 80 {
    print("B")
} else {
    print("C")
}

# For loop
for item in items {
    print(item)
}

# While loop
let count = 0
while count < 5 {
    print(count)
    count += 1
}
```

### Pattern Matching

```pylite
match command {
    case "start" {
        start_server()
    }
    case "stop" {
        stop_server()
    }
    case value if value.startswith("set:") {
        handle_set(value)
    }
    default {
        print("Unknown command")
    }
}
```

### Classes

```pylite
class Animal {
    fn init(self, name) {
        self.name = name
    }
    
    fn speak(self) {
        print(f"{self.name} makes a sound")
    }
}

# Inheritance
class Dog : Animal {
    fn init(self, name, breed) {
        self.name = name
        self.breed = breed
    }
    
    fn speak(self) {
        print(f"{self.name} barks!")
    }
}

# Create instance
let dog = new Dog("Buddy", "Labrador")
dog.speak()  # Buddy barks!
```

### Error Handling

```pylite
try {
    risky_operation()
} except ValueError as e {
    print(f"Value error: {e}")
} except TypeError as e {
    print(f"Type error: {e}")
} except {
    print("Unknown error")
} finally {
    cleanup()
}
```

### Comprehensions

```pylite
# List comprehension
let squares = [x ** 2 for x in range(10)]
let evens = [x for x in range(20) if x % 2 == 0]

# Dict comprehension
let square_map = {x: x ** 2 for x in range(5)}

# Set comprehension
let unique_squares = {x ** 2 for x in [1, -1, 2, -2, 3]}
```

### Async/Await

```pylite
async fn fetch_data(url) {
    let response = await http_get(url)
    return await response.json()
}

async fn main() {
    let data = await fetch_data("https://api.example.com/data")
    print(data)
}
```

---

## Examples

The `examples/` directory contains comprehensive examples:

| File | Description |
|------|-------------|
| `hello.pl` | Basic "Hello, World!" |
| `functions.pl` | Function declarations and calls |
| `control_flow.pl` | If/else, loops, break/continue |
| `data_structures.pl` | Lists, dicts, sets |
| `classes.pl` | OOP with classes and inheritance |
| `advanced.pl` | Lambda, list comp, try-except |
| `new_features.pl` | All v2.0 features demo |
| `comprehensive.pl` | Complete language showcase |

Run any example:

```bash
python main.py examples/hello.pl -r
```

---

## Documentation

For more detailed documentation, see:

- **[Language Reference](docs/LANGUAGE_REFERENCE.md)** - Complete syntax documentation
- **[Developer Guide](docs/DEVELOPER_GUIDE.md)** - Architecture and internals
- **[API Reference](docs/API_REFERENCE.md)** - Using PyLite as a library
- **[Contributing](CONTRIBUTING.md)** - How to contribute

---

## Using PyLite as a Library

```python
from src.pylite import Transpiler

# Create transpiler instance
transpiler = Transpiler(debug=False)

# Transpile code string
pylite_code = '''
let x = 10
let y = 20
print(f"Sum: {x + y}")
'''

python_code = transpiler.transpile(pylite_code)
print(python_code)

# Transpile file
python_code = transpiler.transpile_file("input.pl", "output.py")
```

---

## Security

PyLite runs transpiled code in a safe execution context:

- Restricted built-ins (no `eval`, `exec`, `open`, `__import__`)
- Sandboxed execution environment
- Safe for educational and development use

---

## Contributing

We welcome contributions! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

```bash
# Run tests
python -m pytest tests/

# Format code
python -m black src/

# Check types
python -m mypy src/
```

---

## License

MIT License - see [LICENSE](LICENSE) for details.

---

## Acknowledgments

PyLite was inspired by:
- TypeScript's approach to JavaScript
- Python's simplicity and power
- Modern language features from Rust, Kotlin, and Swift

---

<p align="center">
  Made with love for the Python community
</p>
