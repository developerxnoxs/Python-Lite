# PyLite Transpiler

## Overview
PyLite adalah bahasa pemrograman baru yang dikompilasi (transpile) ke Python. Konsepnya mirip dengan TypeScript yang dikompilasi ke JavaScript menggunakan tsc. Tujuannya adalah memudahkan developer menulis kode Python dengan sintaks yang lebih efisien dan mudah dibaca.

## Current State
- **Status**: MVP Complete
- **Version**: 1.0.0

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
│   └── comprehensive.pl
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

### Functions
```
fn add(a, b) {
    return a + b
}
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
```

## Recent Changes
- 2024-12-11: Initial MVP release with lexer, parser, code generator, and CLI
- All core features working: variables, functions, classes, control flow, data structures

## Known Limitations (Future Enhancements)
- `new` keyword is syntactic sugar (translates directly to class instantiation)
- No type checking system (planned for future version)
- REPL executes in shared namespace (use with caution)
