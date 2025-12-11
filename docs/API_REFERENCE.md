# PyLite API Reference

Complete API documentation for using PyLite as a Python library.

---

## Table of Contents

1. [Installation](#installation)
2. [Quick Start](#quick-start)
3. [Transpiler Class](#transpiler-class)
4. [Lexer Class](#lexer-class)
5. [Parser Class](#parser-class)
6. [CodeGenerator Class](#codegenerator-class)
7. [Token Class](#token-class)
8. [AST Nodes](#ast-nodes)
9. [Exceptions](#exceptions)
10. [Examples](#examples)

---

## Installation

```python
# Add to your project
import sys
sys.path.insert(0, '/path/to/pylite')

from src.pylite import Transpiler, Lexer, Parser, CodeGenerator
```

---

## Quick Start

```python
from src.pylite import Transpiler

# Create transpiler
transpiler = Transpiler()

# Transpile code
pylite_code = '''
let x = 10
let y = 20
print(f"Sum: {x + y}")
'''

python_code = transpiler.transpile(pylite_code)
print(python_code)
# Output:
# x = 10
# y = 20
# print(f"Sum: {(x + y)}")
```

---

## Transpiler Class

The main class for transpiling PyLite code to Python.

### `class Transpiler`

```python
from src.pylite import Transpiler
```

#### Constructor

```python
Transpiler(debug: bool = False)
```

**Parameters:**
- `debug` (bool): Enable debug output showing tokens and AST. Default: `False`

**Example:**

```python
# Normal mode
transpiler = Transpiler()

# Debug mode
transpiler = Transpiler(debug=True)
```

---

#### `transpile(source: str) -> str`

Transpile PyLite source code to Python.

**Parameters:**
- `source` (str): PyLite source code

**Returns:**
- `str`: Generated Python code

**Raises:**
- `TranspileError`: If lexing, parsing, or code generation fails

**Example:**

```python
transpiler = Transpiler()

code = '''
fn greet(name) {
    return f"Hello, {name}!"
}
'''

python_code = transpiler.transpile(code)
print(python_code)
# Output:
# def greet(name):
#     return f"Hello, {name}!"
```

---

#### `transpile_file(input_path: str, output_path: str = None) -> str`

Transpile a PyLite file to Python.

**Parameters:**
- `input_path` (str): Path to input PyLite file
- `output_path` (str, optional): Path to write output Python file

**Returns:**
- `str`: Generated Python code

**Raises:**
- `TranspileError`: If transpilation fails
- `FileNotFoundError`: If input file doesn't exist
- `IOError`: If file operations fail

**Example:**

```python
transpiler = Transpiler()

# Just transpile (returns code)
python_code = transpiler.transpile_file("script.pl")

# Transpile and save
python_code = transpiler.transpile_file("script.pl", "script.py")
```

---

## Lexer Class

The lexer (tokenizer) converts source code into tokens.

### `class Lexer`

```python
from src.pylite.lexer import Lexer
```

#### Constructor

```python
Lexer(source: str)
```

**Parameters:**
- `source` (str): PyLite source code to tokenize

**Example:**

```python
lexer = Lexer("let x = 10")
```

---

#### `tokenize() -> List[Token]`

Tokenize the source code.

**Returns:**
- `List[Token]`: List of tokens

**Raises:**
- `LexerError`: If an invalid character or token is encountered

**Example:**

```python
from src.pylite.lexer import Lexer

lexer = Lexer("let x = 10")
tokens = lexer.tokenize()

for token in tokens:
    print(f"{token.type.name}: {token.value}")

# Output:
# LET: let
# IDENTIFIER: x
# ASSIGN: =
# INTEGER: 10
# EOF: None
```

---

#### Properties

| Property | Type | Description |
|----------|------|-------------|
| `source` | str | Original source code |
| `pos` | int | Current position in source |
| `line` | int | Current line number |
| `column` | int | Current column number |
| `tokens` | List[Token] | Accumulated tokens |
| `current_char` | str \| None | Character at current position |

---

## Parser Class

The parser builds an AST from tokens.

### `class Parser`

```python
from src.pylite.parser import Parser
```

#### Constructor

```python
Parser(tokens: List[Token])
```

**Parameters:**
- `tokens` (List[Token]): List of tokens from the lexer

**Example:**

```python
from src.pylite.lexer import Lexer
from src.pylite.parser import Parser

lexer = Lexer("let x = 10")
tokens = lexer.tokenize()
parser = Parser(tokens)
```

---

#### `parse() -> Program`

Parse tokens into an AST.

**Returns:**
- `Program`: The root AST node containing all statements

**Raises:**
- `ParserError`: If parsing fails due to syntax errors

**Example:**

```python
from src.pylite.lexer import Lexer
from src.pylite.parser import Parser

source = """
fn add(a, b) {
    return a + b
}
"""

lexer = Lexer(source)
tokens = lexer.tokenize()

parser = Parser(tokens)
ast = parser.parse()

print(f"Number of statements: {len(ast.statements)}")
print(f"First statement type: {type(ast.statements[0]).__name__}")

# Output:
# Number of statements: 1
# First statement type: FunctionDeclaration
```

---

#### Properties

| Property | Type | Description |
|----------|------|-------------|
| `tokens` | List[Token] | Input token list |
| `pos` | int | Current token position |
| `current_token` | Token | Token at current position |

---

## CodeGenerator Class

The code generator transforms AST to Python code.

### `class CodeGenerator`

```python
from src.pylite.codegen import CodeGenerator
```

#### Constructor

```python
CodeGenerator()
```

**Example:**

```python
generator = CodeGenerator()
```

---

#### `generate(node: ASTNode) -> str`

Generate Python code from an AST node.

**Parameters:**
- `node` (ASTNode): Any AST node (usually a Program)

**Returns:**
- `str`: Generated Python code

**Raises:**
- `CodeGeneratorError`: If no generator exists for a node type

**Example:**

```python
from src.pylite.lexer import Lexer
from src.pylite.parser import Parser
from src.pylite.codegen import CodeGenerator

source = "let x = 10"

lexer = Lexer(source)
tokens = lexer.tokenize()

parser = Parser(tokens)
ast = parser.parse()

generator = CodeGenerator()
python_code = generator.generate(ast)

print(python_code)
# Output: x = 10
```

---

#### Properties

| Property | Type | Description |
|----------|------|-------------|
| `indent_level` | int | Current indentation level |
| `indent_str` | str | String used for each indent level (default: 4 spaces) |

---

## Token Class

Represents a single token from the lexer.

### `class Token`

```python
from src.pylite.tokens import Token, TokenType
```

#### Structure

```python
@dataclass
class Token:
    type: TokenType
    value: Any
    line: int
    column: int
```

**Fields:**

| Field | Type | Description |
|-------|------|-------------|
| `type` | TokenType | Type of the token |
| `value` | Any | Value of the token (literal value, identifier name, etc.) |
| `line` | int | Line number (1-indexed) |
| `column` | int | Column number (1-indexed) |

**Example:**

```python
from src.pylite.tokens import Token, TokenType

token = Token(
    type=TokenType.INTEGER,
    value=42,
    line=1,
    column=5
)

print(token)
# Token(INTEGER, 42, line=1, col=5)
```

---

### `class TokenType`

Enumeration of all token types.

```python
from src.pylite.tokens import TokenType
```

#### Token Categories

**Literals:**
- `INTEGER`, `FLOAT`, `STRING`, `FSTRING`, `BOOLEAN`

**Keywords:**
- `LET`, `CONST`, `FN`, `RETURN`, `IF`, `ELIF`, `ELSE`
- `FOR`, `WHILE`, `BREAK`, `CONTINUE`, `IN`
- `CLASS`, `NEW`, `SELF`
- `TRY`, `EXCEPT`, `FINALLY`, `RAISE`
- `MATCH`, `CASE`, `DEFAULT`, `WITH`
- `ASYNC`, `AWAIT`, `LAMBDA`
- `AND`, `OR`, `NOT`
- `TRUE`, `FALSE`, `NONE`
- `IMPORT`, `FROM`, `AS`
- `PRINT`, `RANGE`, `LEN`

**Operators:**
- `PLUS`, `MINUS`, `MULTIPLY`, `DIVIDE`, `MODULO`, `POWER`, `FLOOR_DIV`
- `ASSIGN`, `PLUS_ASSIGN`, `MINUS_ASSIGN`, `MULTIPLY_ASSIGN`, `DIVIDE_ASSIGN`
- `WALRUS` (`:=`)
- `EQ`, `NEQ`, `LT`, `GT`, `LTE`, `GTE`

**Punctuation:**
- `LPAREN`, `RPAREN`, `LBRACE`, `RBRACE`, `LBRACKET`, `RBRACKET`
- `COMMA`, `COLON`, `SEMICOLON`, `DOT`, `ARROW`, `PIPE`, `AT`

**Special:**
- `IDENTIFIER`, `NEWLINE`, `EOF`, `COMMENT`

---

## AST Nodes

All AST node classes are defined in `src/pylite/ast_nodes.py`.

### Base Classes

```python
from src.pylite.ast_nodes import ASTNode, Statement, Expression
```

#### `ASTNode`

Base class for all AST nodes.

```python
@dataclass
class ASTNode:
    line: int = 0
    column: int = 0
```

#### `Statement(ASTNode)`

Base class for all statement nodes.

#### `Expression(ASTNode)`

Base class for all expression nodes.

---

### Statement Nodes

#### `Program`

```python
@dataclass
class Program(ASTNode):
    statements: List[Statement]
```

#### `VariableDeclaration`

```python
@dataclass
class VariableDeclaration(Statement):
    name: str
    value: Optional[Expression]
    is_const: bool
```

#### `FunctionDeclaration`

```python
@dataclass
class FunctionDeclaration(Statement):
    name: str
    parameters: List[Union[str, Parameter]]
    body: List[Statement]
    decorators: List[Expression]
    is_async: bool
```

#### `ClassDeclaration`

```python
@dataclass
class ClassDeclaration(Statement):
    name: str
    parent: Optional[str]
    body: List[Statement]
    decorators: List[Expression]
```

#### `IfStatement`

```python
@dataclass
class IfStatement(Statement):
    condition: Expression
    then_body: List[Statement]
    elif_clauses: List[tuple]  # (condition, body)
    else_body: List[Statement]
```

#### `ForStatement`

```python
@dataclass
class ForStatement(Statement):
    variable: str
    iterable: Expression
    body: List[Statement]
```

#### `WhileStatement`

```python
@dataclass
class WhileStatement(Statement):
    condition: Expression
    body: List[Statement]
```

#### `TryStatement`

```python
@dataclass
class TryStatement(Statement):
    try_body: List[Statement]
    except_handlers: List[ExceptHandler]
    finally_body: List[Statement]
```

#### `MatchStatement`

```python
@dataclass
class MatchStatement(Statement):
    subject: Expression
    cases: List[CaseClause]
```

#### `WithStatement`

```python
@dataclass
class WithStatement(Statement):
    items: List[WithItem]
    body: List[Statement]
    is_async: bool
```

---

### Expression Nodes

#### `NumberLiteral`

```python
@dataclass
class NumberLiteral(Expression):
    value: Union[int, float]
```

#### `StringLiteral`

```python
@dataclass
class StringLiteral(Expression):
    value: str
```

#### `FStringLiteral`

```python
@dataclass
class FStringLiteral(Expression):
    parts: List[tuple]  # [('text', str) | ('expr', str)]
```

#### `BinaryOp`

```python
@dataclass
class BinaryOp(Expression):
    left: Expression
    operator: str
    right: Expression
```

#### `FunctionCall`

```python
@dataclass
class FunctionCall(Expression):
    callee: Expression
    arguments: List[Expression]
    keyword_args: List[tuple]
```

#### `LambdaExpression`

```python
@dataclass
class LambdaExpression(Expression):
    parameters: List[Union[str, Parameter]]
    body: Expression
```

#### `ListComprehension`

```python
@dataclass
class ListComprehension(Expression):
    expression: Expression
    variable: str
    iterable: Expression
    condition: Optional[Expression]
```

---

## Exceptions

### `TranspileError`

Main exception for transpilation errors.

```python
from src.pylite.transpiler import TranspileError

try:
    transpiler.transpile(code)
except TranspileError as e:
    print(f"Error: {e.message}")
    if e.source_error:
        print(f"Caused by: {e.source_error}")
```

### `LexerError`

Raised when tokenization fails.

```python
from src.pylite.lexer import LexerError

try:
    lexer.tokenize()
except LexerError as e:
    print(f"Lexer error at line {e.line}, column {e.column}: {e.message}")
```

### `ParserError`

Raised when parsing fails.

```python
from src.pylite.parser import ParserError

try:
    parser.parse()
except ParserError as e:
    print(f"Parser error: {e.message}")
    print(f"At token: {e.token}")
```

### `CodeGeneratorError`

Raised when code generation fails.

```python
from src.pylite.codegen import CodeGeneratorError

try:
    generator.generate(ast)
except CodeGeneratorError as e:
    print(f"Code generation error: {e.message}")
    print(f"At node: {e.node}")
```

---

## Examples

### Complete Transpilation Pipeline

```python
from src.pylite import Transpiler
from src.pylite.lexer import Lexer
from src.pylite.parser import Parser
from src.pylite.codegen import CodeGenerator

source = '''
class Calculator {
    fn init(self) {
        self.result = 0
    }
    
    fn add(self, x) {
        self.result += x
        return self.result
    }
}

let calc = new Calculator()
print(calc.add(10))
print(calc.add(5))
'''

# Option 1: Use Transpiler class (recommended)
transpiler = Transpiler()
python_code = transpiler.transpile(source)

# Option 2: Manual pipeline
lexer = Lexer(source)
tokens = lexer.tokenize()

parser = Parser(tokens)
ast = parser.parse()

generator = CodeGenerator()
python_code = generator.generate(ast)

print(python_code)
```

### AST Inspection

```python
from src.pylite.lexer import Lexer
from src.pylite.parser import Parser

source = '''
fn factorial(n) {
    if n <= 1 {
        return 1
    }
    return n * factorial(n - 1)
}
'''

lexer = Lexer(source)
tokens = lexer.tokenize()

parser = Parser(tokens)
ast = parser.parse()

# Inspect the AST
for stmt in ast.statements:
    print(f"Statement: {type(stmt).__name__}")
    
    if hasattr(stmt, 'name'):
        print(f"  Name: {stmt.name}")
    
    if hasattr(stmt, 'parameters'):
        print(f"  Parameters: {stmt.parameters}")
    
    if hasattr(stmt, 'body'):
        print(f"  Body statements: {len(stmt.body)}")
```

### Error Handling

```python
from src.pylite import Transpiler
from src.pylite.transpiler import TranspileError

transpiler = Transpiler()

# Test various error cases
test_cases = [
    ("let x = ", "Incomplete statement"),
    ("fn {}", "Missing function name"),
    ("let = 10", "Missing variable name"),
]

for code, description in test_cases:
    try:
        transpiler.transpile(code)
    except TranspileError as e:
        print(f"{description}:")
        print(f"  Error: {e.message}")
```

### Batch Processing

```python
from src.pylite import Transpiler
import os

transpiler = Transpiler()

def transpile_directory(input_dir, output_dir):
    os.makedirs(output_dir, exist_ok=True)
    
    for filename in os.listdir(input_dir):
        if filename.endswith('.pl') or filename.endswith('.pylite'):
            input_path = os.path.join(input_dir, filename)
            output_filename = filename.rsplit('.', 1)[0] + '.py'
            output_path = os.path.join(output_dir, output_filename)
            
            try:
                transpiler.transpile_file(input_path, output_path)
                print(f"Transpiled: {filename} -> {output_filename}")
            except Exception as e:
                print(f"Error processing {filename}: {e}")

# Usage
transpile_directory("src_pylite/", "output_python/")
```

---

<p align="center">
PyLite API Reference v2.0.0
</p>
