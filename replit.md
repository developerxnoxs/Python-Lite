# PyLite Transpiler

## Overview
PyLite adalah bahasa pemrograman baru yang dikompilasi (transpile) ke Python. Konsepnya mirip dengan TypeScript yang dikompilasi ke JavaScript menggunakan tsc. Tujuannya adalah memudahkan developer menulis kode Python dengan sintaks yang lebih efisien dan mudah dibaca.

## Current State
- **Status**: MVP Complete + Advanced Features + Extended Features
- **Version**: 2.0.0

## Project Architecture

### Directory Structure
```
/
├── main.py                 # Entry point untuk CLI
├── src/
│   └── pylite/
│       ├── __init__.py     # Package exports
│       ├── tokens.py       # Token dan keyword definitions
│       ├── lexer.py        # Tokenizer/Lexer
│       ├── ast_nodes.py    # AST node definitions
│       ├── parser.py       # Parser (tokens -> AST)
│       ├── codegen.py      # Code generator (AST -> Python)
│       ├── transpiler.py   # Main transpiler class
│       └── cli.py          # Command-line interface
├── examples/               # Contoh file PyLite
│   ├── hello.pl
│   ├── functions.pl
│   ├── control_flow.pl
│   ├── data_structures.pl
│   ├── classes.pl
│   ├── comprehensive.pl
│   ├── advanced.pl         # Lambda, list comp, try-except
│   └── new_features.pl     # All new v2.0 features
└── replit.md              # Project documentation
```

### Components
1. **Lexer** - Tokenisasi source code menjadi tokens
2. **Parser** - Membangun Abstract Syntax Tree (AST) dari tokens
3. **Code Generator** - Mengubah AST menjadi kode Python yang valid
4. **Transpiler** - Orchestrator yang menggabungkan semua komponen
5. **CLI** - Interface command-line untuk menjalankan transpiler

## PyLite Syntax

### Variable Declaration
```
let x = 10          # Mutable variable
const PI = 3.14     # Constant
```

### Functions with Default Parameters
```
fn greet(name = "World", greeting = "Hello") {
    print(f"{greeting}, {name}!")
}

fn add(a, b) {
    return a + b
}
```

### Lambda Expressions with Defaults
```
let double = |x| x * 2
let add = |a, b| a + b
let power = |base, exp = 2| base ** exp
```

### F-Strings (String Interpolation)
```
let name = "PyLite"
let message = f"Hello, {name}!"
let result = f"2 + 2 = {2 + 2}"
```

### Control Flow
```
if condition {
    # ...
} elif other {
    # ...
} else {
    # ...
}

for item in list {
    # ...
}

while condition {
    # ...
}
```

### Match/Case (Pattern Matching)
```
match value {
    case 1 {
        print("One")
    }
    case 2 if value > 0 {
        print("Two with guard")
    }
    default {
        print("Other")
    }
}
```

### With Statement (Context Managers)
```
with open("file.txt") as f {
    let content = f.read()
}

with resource1 as r1, resource2 as r2 {
    # Multiple context managers
}
```

### Ternary Expressions
```
let status = "adult" if age >= 18 else "minor"
```

### Walrus Operator
```
if (n := len(data)) > 5 {
    print(f"Has {n} items")
}
```

### List Comprehensions
```
let squares = [x ** 2 for x in [1, 2, 3, 4, 5]]
let evens = [x for x in range(10) if x % 2 == 0]
```

### Dict Comprehensions
```
let squares = {x: x ** 2 for x in range(5)}
let word_lens = {word: len(word) for word in words}
```

### Set Literals and Comprehensions
```
let unique = {1, 2, 3, 4, 5}
let squares = {x ** 2 for x in range(5)}
```

### Slice Expressions
```
let items = [0, 1, 2, 3, 4, 5]
let first_three = items[0:3]
let last_two = items[-2:]
let reversed = items[::-1]
let every_second = items[::2]
```

### Decorators
```
@decorator
fn my_function() {
    return "Hello"
}

@decorator_with_args("param")
class MyClass {
    # ...
}
```

### Try-Except-Finally with Multiple Handlers
```
try {
    risky_operation()
} except ValueError as e {
    print("Value error:", e)
} except TypeError as e {
    print("Type error:", e)
} except {
    print("Unknown error")
} finally {
    cleanup()
}
```

### Async/Await
```
async fn fetch_data(url) {
    let response = await http_get(url)
    return response
}
```

### Classes
```
class Animal {
    fn init(self, name) {
        self.name = name
    }
}

class Dog : Animal {
    # inheritance
}
```

## Usage

### CLI Commands
```bash
# Transpile file
python main.py input.pl -o output.py

# Transpile and run
python main.py input.pl -r

# Debug mode
python main.py input.pl -d

# REPL mode
python main.py --repl

# Direct code
python main.py -c "let x = 10; print(x)"

# Watch mode (auto-recompile on changes)
python main.py input.pl -w
```

## Security Features
- Safe execution context with restricted built-ins
- Dangerous operations (eval, exec, open, __import__) are blocked
- Classes and inheritance work within the safe sandbox

## Recent Changes
- 2024-12-11: Initial MVP release with lexer, parser, code generator, and CLI
- 2024-12-11: Added advanced features:
  - Lambda expressions: `|x| x * 2`
  - List comprehensions: `[x for x in items if condition]`
  - Ternary expressions: `a if condition else b`
  - Try-except-finally blocks
  - Raise statements
  - Extended safe built-ins for class creation
  - Watch mode for auto-recompile
- 2024-12-11: Version 2.0 - Extended features:
  - F-Strings: `f"Hello {name}!"`
  - Default parameters: `fn greet(name = "World") {}`
  - Set literals: `{1, 2, 3}`
  - Set comprehensions: `{x for x in items}`
  - Dict comprehensions: `{k: v for k, v in items}`
  - Slice expressions: `list[1:5:2]`
  - Decorators: `@decorator fn func() {}`
  - Match/Case statements (pattern matching)
  - With statements (context managers)
  - Multiple except handlers
  - Async/await syntax
  - Walrus operator: `(n := value)`
  - Lambda with default parameters

## Known Limitations (Future Enhancements)
- `new` keyword is syntactic sugar (translates directly to class instantiation)
- No type checking system (planned for future version)
- REPL executes in shared namespace (use with caution)
- Async functions require asyncio runtime to execute
