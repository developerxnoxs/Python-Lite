# PyLite Transpiler

## Overview

PyLite adalah bahasa pemrograman baru yang dikompilasi (transpile) ke Python. Konsepnya mirip dengan TypeScript yang dikompilasi ke JavaScript menggunakan `tsc`. Tujuannya adalah memudahkan developer menulis kode Python dengan sintaks yang lebih efisien dan mudah dibaca.

**Key Features:**
- Sintaks curly brace `{}` untuk blok kode (bukan indentasi)
- Deklarasi variabel modern dengan `let` dan `const`
- Lambda expressions dengan sintaks pipe `|x| x * 2`
- F-string support untuk string interpolation
- Pattern matching dengan `match/case`
- Async/await support
- Decorators, comprehensions, dan banyak lagi

## Current State

- **Status**: Production Ready
- **Version**: 2.0.0
- **License**: MIT

## Project Architecture

### Directory Structure

```
/
├── main.py                     # Entry point untuk CLI
├── src/
│   └── pylite/
│       ├── __init__.py         # Package exports
│       ├── tokens.py           # Token dan keyword definitions
│       ├── lexer.py            # Tokenizer/Lexer
│       ├── ast_nodes.py        # AST node definitions
│       ├── parser.py           # Parser (tokens -> AST)
│       ├── codegen.py          # Code generator (AST -> Python)
│       ├── transpiler.py       # Main transpiler class
│       └── cli.py              # Command-line interface
├── examples/                   # Contoh file PyLite
│   ├── hello.pl
│   ├── functions.pl
│   ├── control_flow.pl
│   ├── data_structures.pl
│   ├── classes.pl
│   ├── comprehensive.pl
│   ├── advanced.pl             # Lambda, list comp, try-except
│   └── new_features.pl         # All new v2.0 features
├── docs/                       # Dokumentasi
│   ├── LANGUAGE_REFERENCE.md   # Referensi bahasa lengkap
│   ├── DEVELOPER_GUIDE.md      # Panduan developer
│   └── API_REFERENCE.md        # Dokumentasi API
├── tests/                      # Unit tests
│   ├── test_lexer.py
│   ├── test_parser.py
│   ├── test_codegen.py
│   └── test_transpiler.py
├── README.md                   # Project documentation
├── CONTRIBUTING.md             # Panduan kontribusi
├── LICENSE                     # MIT License
├── pyproject.toml              # Project configuration
└── replit.md                   # This file
```

### Core Components

1. **Lexer** (`src/pylite/lexer.py`)
   - Tokenisasi source code menjadi tokens
   - Mengenali keywords, operators, literals
   - Tracking line dan column untuk error reporting

2. **Parser** (`src/pylite/parser.py`)
   - Membangun Abstract Syntax Tree (AST) dari tokens
   - Recursive descent parser
   - Operator precedence handling

3. **Code Generator** (`src/pylite/codegen.py`)
   - Mengubah AST menjadi kode Python yang valid
   - Visitor pattern untuk node traversal
   - Proper indentation management

4. **Transpiler** (`src/pylite/transpiler.py`)
   - Orchestrator yang menggabungkan semua komponen
   - Error handling dan reporting
   - Debug mode untuk development

5. **CLI** (`src/pylite/cli.py`)
   - Interface command-line untuk menjalankan transpiler
   - REPL mode, watch mode, file processing

## PyLite Syntax Quick Reference

### Variable Declaration
```pylite
let x = 10          # Mutable variable
const PI = 3.14     # Constant
```

### Functions
```pylite
fn add(a, b) {
    return a + b
}

fn greet(name = "World") {
    print(f"Hello, {name}!")
}
```

### Lambda Expressions
```pylite
let double = |x| x * 2
let add = |a, b| a + b
let power = |base, exp = 2| base ** exp
```

### F-Strings
```pylite
let name = "PyLite"
let message = f"Hello, {name}!"
```

### Control Flow
```pylite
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

### Pattern Matching
```pylite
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

### Classes
```pylite
class Animal {
    fn init(self, name) {
        self.name = name
    }
}

class Dog : Animal {
    fn bark(self) {
        print("Woof!")
    }
}

let dog = new Dog("Buddy")
```

### Error Handling
```pylite
try {
    risky_operation()
} except ValueError as e {
    print(f"Error: {e}")
} finally {
    cleanup()
}
```

### Async/Await
```pylite
async fn fetch_data(url) {
    let response = await http_get(url)
    return response
}
```

## Usage

### CLI Commands

```bash
# Transpile file ke stdout
python main.py input.pl

# Transpile dan simpan ke file
python main.py input.pl -o output.py

# Transpile dan run
python main.py input.pl -r

# Debug mode (tampilkan tokens dan AST)
python main.py input.pl -d

# REPL mode
python main.py --repl

# Execute code langsung
python main.py -c "let x = 10; print(x)"

# Watch mode (auto-recompile)
python main.py input.pl -w
```

### Using as Library

```python
from src.pylite import Transpiler

transpiler = Transpiler()

# Transpile code string
python_code = transpiler.transpile('''
let x = 10
print(f"Value: {x}")
''')

# Transpile file
python_code = transpiler.transpile_file("script.pl", "script.py")
```

## Running Tests

```bash
# Install pytest
pip install pytest pytest-cov

# Run all tests
python -m pytest tests/ -v

# Run with coverage
python -m pytest tests/ --cov=src/pylite
```

## Documentation

- **[README.md](README.md)** - Main project documentation
- **[docs/LANGUAGE_REFERENCE.md](docs/LANGUAGE_REFERENCE.md)** - Complete syntax reference
- **[docs/DEVELOPER_GUIDE.md](docs/DEVELOPER_GUIDE.md)** - Architecture and internals
- **[docs/API_REFERENCE.md](docs/API_REFERENCE.md)** - Library API documentation
- **[CONTRIBUTING.md](CONTRIBUTING.md)** - Contribution guidelines

## Security Features

- Safe execution context dengan restricted built-ins
- Operasi berbahaya (eval, exec, open, __import__) diblokir
- Classes dan inheritance bekerja dalam safe sandbox

## Recent Changes

### Version 2.0.0 (2024-12-11)
- Extended language features:
  - F-Strings: `f"Hello {name}!"`
  - Default parameters: `fn greet(name = "World") {}`
  - Set literals dan comprehensions
  - Dict comprehensions
  - Slice expressions
  - Decorators
  - Match/Case (pattern matching)
  - With statements (context managers)
  - Multiple except handlers
  - Async/await syntax
  - Walrus operator
  - Lambda with default parameters
- Comprehensive documentation
- Unit test suite
- Package distribution setup

### Version 1.0.0 (2024-12-11)
- Initial MVP release
- Lexer, parser, code generator, CLI
- Lambda expressions
- List comprehensions
- Try-except-finally blocks
- Watch mode

## Known Limitations

- `new` keyword adalah syntactic sugar (translate langsung ke class instantiation)
- Belum ada type checking system (planned for future)
- REPL executes dalam shared namespace
- Async functions memerlukan asyncio runtime

## User Preferences

- Dokumentasi dalam Bahasa Indonesia dan Inggris
- Fokus pada developer experience
- Clear error messages
