# PyLite Developer Guide

A comprehensive guide for developers who want to understand, extend, or contribute to the PyLite transpiler.

---

## Table of Contents

1. [Architecture Overview](#1-architecture-overview)
2. [Compilation Pipeline](#2-compilation-pipeline)
3. [Lexer (Tokenizer)](#3-lexer-tokenizer)
4. [Parser](#4-parser)
5. [Abstract Syntax Tree (AST)](#5-abstract-syntax-tree-ast)
6. [Code Generator](#6-code-generator)
7. [Transpiler Orchestration](#7-transpiler-orchestration)
8. [CLI Implementation](#8-cli-implementation)
9. [Extending PyLite](#9-extending-pylite)
10. [Testing](#10-testing)
11. [Debugging](#11-debugging)
12. [Best Practices](#12-best-practices)

---

## 1. Architecture Overview

PyLite follows a classic compiler architecture with three main phases:

```
┌─────────────┐     ┌────────┐     ┌─────────┐     ┌───────────┐
│ Source Code │ ──▶ │ Lexer  │ ──▶ │ Parser  │ ──▶ │ Code Gen  │
│   (.pl)     │     │        │     │         │     │           │
└─────────────┘     └────────┘     └─────────┘     └───────────┘
                        │              │                │
                        ▼              ▼                ▼
                    [Tokens]        [AST]        [Python Code]
```

### Directory Structure

```
src/pylite/
├── __init__.py      # Package exports
├── tokens.py        # Token and keyword definitions
├── lexer.py         # Tokenization (source → tokens)
├── ast_nodes.py     # AST node class definitions
├── parser.py        # Parsing (tokens → AST)
├── codegen.py       # Code generation (AST → Python)
├── transpiler.py    # Main orchestrator
└── cli.py           # Command-line interface
```

### Data Flow

1. **Input**: PyLite source code (string)
2. **Lexer**: Produces a list of `Token` objects
3. **Parser**: Builds an Abstract Syntax Tree (AST)
4. **Code Generator**: Traverses AST and emits Python code
5. **Output**: Valid Python source code (string)

---

## 2. Compilation Pipeline

### 2.1 Phase 1: Lexical Analysis

The lexer scans the source code character by character and produces tokens.

```python
# Input
"let x = 10"

# Output (tokens)
[
    Token(LET, "let", line=1, col=1),
    Token(IDENTIFIER, "x", line=1, col=5),
    Token(ASSIGN, "=", line=1, col=7),
    Token(INTEGER, 10, line=1, col=9),
    Token(EOF, None, line=1, col=11)
]
```

### 2.2 Phase 2: Parsing

The parser consumes tokens and builds a tree structure representing the program.

```python
# Input tokens for "let x = 10"

# Output (AST)
Program(
    statements=[
        VariableDeclaration(
            name="x",
            value=NumberLiteral(value=10),
            is_const=False
        )
    ]
)
```

### 2.3 Phase 3: Code Generation

The code generator traverses the AST and produces Python code.

```python
# Input (AST for "let x = 10")

# Output
"x = 10"
```

---

## 3. Lexer (Tokenizer)

### Location: `src/pylite/lexer.py`

### 3.1 Token Types

Defined in `tokens.py`:

```python
class TokenType(Enum):
    # Literals
    INTEGER = auto()
    FLOAT = auto()
    STRING = auto()
    FSTRING = auto()
    BOOLEAN = auto()
    IDENTIFIER = auto()
    
    # Keywords
    LET = auto()
    CONST = auto()
    FN = auto()
    # ... more keywords
    
    # Operators
    PLUS = auto()
    MINUS = auto()
    MULTIPLY = auto()
    # ... more operators
    
    # Special
    NEWLINE = auto()
    EOF = auto()
```

### 3.2 Token Structure

```python
@dataclass
class Token:
    type: TokenType
    value: Any
    line: int
    column: int
```

### 3.3 Lexer Methods

Key methods in the `Lexer` class:

```python
class Lexer:
    def __init__(self, source: str):
        self.source = source
        self.pos = 0
        self.line = 1
        self.column = 1
        self.tokens = []
    
    def tokenize(self) -> List[Token]:
        """Main entry point - tokenize entire source"""
        
    def advance(self) -> str:
        """Move to next character"""
        
    def peek(self, offset=1) -> str:
        """Look ahead without consuming"""
        
    def read_string(self) -> Token:
        """Parse string literal"""
        
    def read_number(self) -> Token:
        """Parse number literal"""
        
    def read_identifier(self) -> Token:
        """Parse identifier or keyword"""
```

### 3.4 How Lexing Works

```python
def tokenize(self):
    while self.current_char is not None:
        # Skip whitespace
        if self.current_char in ' \t\r':
            self.skip_whitespace()
            continue
        
        # Handle comments
        if self.current_char == '#':
            self.skip_comment()
            continue
        
        # Handle newlines
        if self.current_char == '\n':
            self.tokens.append(Token(TokenType.NEWLINE, ...))
            self.advance()
            continue
        
        # Handle strings
        if self.current_char in '"\'':
            self.tokens.append(self.read_string())
            continue
        
        # Handle numbers
        if self.current_char.isdigit():
            self.tokens.append(self.read_number())
            continue
        
        # Handle identifiers/keywords
        if self.current_char.isalpha() or self.current_char == '_':
            self.tokens.append(self.read_identifier())
            continue
        
        # Handle operators
        # ...
    
    self.tokens.append(Token(TokenType.EOF, ...))
    return self.tokens
```

### 3.5 Error Handling

```python
class LexerError(Exception):
    def __init__(self, message: str, line: int, column: int):
        self.message = message
        self.line = line
        self.column = column
```

---

## 4. Parser

### Location: `src/pylite/parser.py`

### 4.1 Parser Structure

The parser uses a **recursive descent** approach:

```python
class Parser:
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0
    
    def parse(self) -> Program:
        """Main entry - parse entire program"""
        
    def parse_statement(self) -> Statement:
        """Parse a single statement"""
        
    def parse_expression(self) -> Expression:
        """Parse an expression"""
```

### 4.2 Parsing Statements

Each statement type has its own parsing method:

```python
def parse_statement(self):
    if self.match(TokenType.LET, TokenType.CONST):
        return self.parse_variable_declaration()
    
    if self.match(TokenType.FN):
        return self.parse_function_declaration()
    
    if self.match(TokenType.IF):
        return self.parse_if_statement()
    
    if self.match(TokenType.FOR):
        return self.parse_for_statement()
    
    if self.match(TokenType.WHILE):
        return self.parse_while_statement()
    
    if self.match(TokenType.CLASS):
        return self.parse_class_declaration()
    
    # ... more statement types
    
    return self.parse_expression_statement()
```

### 4.3 Expression Parsing

Expressions are parsed with operator precedence:

```python
def parse_expression(self):
    return self.parse_ternary()

def parse_ternary(self):
    # expr if condition else expr
    expr = self.parse_or()
    if self.match(TokenType.IF):
        condition = self.parse_or()
        self.expect(TokenType.ELSE)
        else_expr = self.parse_ternary()
        return TernaryExpression(condition, expr, else_expr)
    return expr

def parse_or(self):
    left = self.parse_and()
    while self.match(TokenType.OR):
        self.advance()
        right = self.parse_and()
        left = BinaryOp(left, 'or', right)
    return left

def parse_and(self):
    left = self.parse_equality()
    while self.match(TokenType.AND):
        self.advance()
        right = self.parse_equality()
        left = BinaryOp(left, 'and', right)
    return left

# ... continues with decreasing precedence
```

### 4.4 Operator Precedence (Low to High)

1. Ternary (`if`/`else`)
2. Logical OR (`or`)
3. Logical AND (`and`)
4. Equality (`==`, `!=`)
5. Comparison (`<`, `>`, `<=`, `>=`)
6. Additive (`+`, `-`)
7. Multiplicative (`*`, `/`, `//`, `%`)
8. Power (`**`)
9. Unary (`not`, `-`)
10. Primary (literals, identifiers, calls)

### 4.5 Helper Methods

```python
def match(self, *token_types: TokenType) -> bool:
    """Check if current token matches any type"""
    return self.current_token.type in token_types

def advance(self) -> Token:
    """Move to next token"""
    token = self.current_token
    self.pos += 1
    return token

def expect(self, token_type: TokenType) -> Token:
    """Consume token of expected type or error"""
    if self.current_token.type != token_type:
        raise ParserError(f"Expected {token_type}", self.current_token)
    return self.advance()

def skip_newlines(self):
    """Skip over newline tokens"""
    while self.match(TokenType.NEWLINE):
        self.advance()
```

---

## 5. Abstract Syntax Tree (AST)

### Location: `src/pylite/ast_nodes.py`

### 5.1 Node Hierarchy

```
ASTNode (base)
├── Program
├── Statement
│   ├── VariableDeclaration
│   ├── Assignment
│   ├── FunctionDeclaration
│   ├── ClassDeclaration
│   ├── IfStatement
│   ├── ForStatement
│   ├── WhileStatement
│   ├── TryStatement
│   ├── MatchStatement
│   ├── WithStatement
│   ├── ReturnStatement
│   ├── BreakStatement
│   ├── ContinueStatement
│   ├── RaiseStatement
│   ├── ImportStatement
│   ├── PrintStatement
│   ├── PassStatement
│   └── ExpressionStatement
└── Expression
    ├── NumberLiteral
    ├── StringLiteral
    ├── FStringLiteral
    ├── BooleanLiteral
    ├── NoneLiteral
    ├── Identifier
    ├── BinaryOp
    ├── UnaryOp
    ├── ListLiteral
    ├── DictLiteral
    ├── SetLiteral
    ├── FunctionCall
    ├── MemberAccess
    ├── IndexAccess
    ├── SliceAccess
    ├── LambdaExpression
    ├── ListComprehension
    ├── DictComprehension
    ├── SetComprehension
    ├── TernaryExpression
    ├── WalrusExpression
    └── AwaitExpression
```

### 5.2 Node Definition Pattern

All nodes use Python dataclasses:

```python
@dataclass
class ASTNode:
    line: int = 0
    column: int = 0

@dataclass
class Statement(ASTNode):
    pass

@dataclass
class Expression(ASTNode):
    pass

@dataclass
class BinaryOp(Expression):
    left: Optional['Expression'] = None
    operator: str = ""
    right: Optional['Expression'] = None

@dataclass
class FunctionDeclaration(Statement):
    name: str = ""
    parameters: List[Union[str, Parameter]] = field(default_factory=list)
    body: List[Statement] = field(default_factory=list)
    return_type: Optional[str] = None
    decorators: List['Expression'] = field(default_factory=list)
    is_async: bool = False
```

### 5.3 AST Example

For this PyLite code:

```pylite
fn add(a, b) {
    return a + b
}
```

The AST would be:

```python
FunctionDeclaration(
    name="add",
    parameters=[
        Parameter(name="a"),
        Parameter(name="b")
    ],
    body=[
        ReturnStatement(
            value=BinaryOp(
                left=Identifier(name="a"),
                operator="+",
                right=Identifier(name="b")
            )
        )
    ],
    decorators=[],
    is_async=False
)
```

---

## 6. Code Generator

### Location: `src/pylite/codegen.py`

### 6.1 Generator Pattern

Uses the visitor pattern - each node type has a generator method:

```python
class CodeGenerator:
    def __init__(self):
        self.indent_level = 0
        self.indent_str = "    "
    
    def generate(self, node: ASTNode) -> str:
        method_name = f"gen_{type(node).__name__}"
        generator = getattr(self, method_name, None)
        if generator is None:
            raise CodeGeneratorError(f"No generator for {type(node).__name__}", node)
        return generator(node)
```

### 6.2 Generator Methods

```python
def gen_Program(self, node: Program) -> str:
    lines = []
    for stmt in node.statements:
        code = self.generate(stmt)
        if code:
            lines.append(code)
    return "\n".join(lines)

def gen_VariableDeclaration(self, node: VariableDeclaration) -> str:
    value = self.generate(node.value) if node.value else "None"
    return f"{self.indent()}{node.name} = {value}"

def gen_FunctionDeclaration(self, node: FunctionDeclaration) -> str:
    decorators = ""
    for dec in node.decorators:
        decorators += f"{self.indent()}@{self.generate(dec)}\n"
    
    async_prefix = "async " if node.is_async else ""
    params = self._generate_params(node.parameters)
    
    lines = [f"{decorators}{self.indent()}{async_prefix}def {node.name}({params}):"]
    
    self.indent_level += 1
    if not node.body:
        lines.append(f"{self.indent()}pass")
    else:
        for stmt in node.body:
            lines.append(self.generate(stmt))
    self.indent_level -= 1
    
    return "\n".join(lines)

def gen_BinaryOp(self, node: BinaryOp) -> str:
    left = self.generate(node.left)
    right = self.generate(node.right)
    return f"({left} {node.operator} {right})"
```

### 6.3 Indentation Management

```python
def indent(self) -> str:
    return self.indent_str * self.indent_level

# Usage in generators
def gen_IfStatement(self, node: IfStatement) -> str:
    lines = [f"{self.indent()}if {condition}:"]
    
    self.indent_level += 1
    for stmt in node.then_body:
        lines.append(self.generate(stmt))
    self.indent_level -= 1
    
    # ... handle elif and else
    return "\n".join(lines)
```

### 6.4 Special Transformations

Some PyLite constructs need special handling:

```python
# Constructor: fn init(...) → def __init__(...)
def gen_FunctionDeclaration(self, node):
    name = node.name
    if name == "init":
        name = "__init__"
    # ...

# new keyword: new Class(...) → Class(...)
def gen_FunctionCall(self, node):
    callee = self.generate(node.callee)
    # 'new' is handled by parser, just generate the call
    args = [self.generate(arg) for arg in node.arguments]
    return f"{callee}({', '.join(args)})"

# Boolean literals: true/false → True/False
def gen_BooleanLiteral(self, node):
    return "True" if node.value else "False"
```

---

## 7. Transpiler Orchestration

### Location: `src/pylite/transpiler.py`

### 7.1 Main Transpiler Class

```python
class Transpiler:
    def __init__(self, debug: bool = False):
        self.debug = debug
    
    def transpile(self, source: str) -> str:
        try:
            # Phase 1: Lexing
            lexer = Lexer(source)
            tokens = lexer.tokenize()
            
            if self.debug:
                print("=== TOKENS ===")
                for token in tokens:
                    print(f"  {token}")
            
            # Phase 2: Parsing
            parser = Parser(tokens)
            ast = parser.parse()
            
            if self.debug:
                print("=== AST ===")
                self._print_ast(ast)
            
            # Phase 3: Code Generation
            generator = CodeGenerator()
            python_code = generator.generate(ast)
            
            if self.debug:
                print("=== GENERATED PYTHON ===")
                print(python_code)
            
            return python_code
            
        except LexerError as e:
            raise TranspileError(f"Lexer Error: {e.message}", e)
        except ParserError as e:
            raise TranspileError(f"Parser Error: {e.message}", e)
        except CodeGeneratorError as e:
            raise TranspileError(f"Code Generation Error: {e.message}", e)
```

### 7.2 File Operations

```python
def transpile_file(self, input_path: str, output_path: str = None) -> str:
    with open(input_path, 'r', encoding='utf-8') as f:
        source = f.read()
    
    python_code = self.transpile(source)
    
    if output_path:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(python_code)
    
    return python_code
```

---

## 8. CLI Implementation

### Location: `src/pylite/cli.py`

### 8.1 Argument Parsing

```python
def main():
    parser = argparse.ArgumentParser(
        prog='pylite',
        description='PyLite transpiler'
    )
    
    parser.add_argument('input', nargs='?')
    parser.add_argument('-o', '--output')
    parser.add_argument('-r', '--run', action='store_true')
    parser.add_argument('-d', '--debug', action='store_true')
    parser.add_argument('--repl', action='store_true')
    parser.add_argument('-c', '--code')
    parser.add_argument('-w', '--watch', action='store_true')
    
    args = parser.parse_args()
    # Handle each mode...
```

### 8.2 Safe Execution

For security, code runs in a restricted sandbox:

```python
SAFE_BUILTINS = {
    '__build_class__': ...,  # Required for class creation
    'print': print,
    'len': len,
    'range': range,
    'str': str,
    'int': int,
    'list': list,
    'dict': dict,
    'set': set,
    # ... other safe builtins
    
    # Exceptions
    'Exception': Exception,
    'ValueError': ValueError,
    'TypeError': TypeError,
    # ...
}

def create_safe_globals():
    return {'__builtins__': SAFE_BUILTINS.copy()}

def execute_code(python_code):
    safe_globals = create_safe_globals()
    exec(python_code, safe_globals)
```

---

## 9. Extending PyLite

### 9.1 Adding a New Keyword

1. **Add token type** in `tokens.py`:

```python
class TokenType(Enum):
    # ...
    YIELD = auto()  # New keyword
```

2. **Add to keywords map** in `tokens.py`:

```python
KEYWORDS = {
    # ...
    "yield": TokenType.YIELD,
}
```

3. **Handle in parser** in `parser.py`:

```python
def parse_statement(self):
    # ...
    if self.match(TokenType.YIELD):
        return self.parse_yield_statement()
```

4. **Add AST node** in `ast_nodes.py`:

```python
@dataclass
class YieldStatement(Statement):
    value: Optional[Expression] = None
```

5. **Add code generator** in `codegen.py`:

```python
def gen_YieldStatement(self, node: YieldStatement) -> str:
    if node.value:
        return f"{self.indent()}yield {self.generate(node.value)}"
    return f"{self.indent()}yield"
```

### 9.2 Adding a New Operator

1. **Add token type** in `tokens.py`:

```python
TokenType.SPACESHIP = auto()  # <=>
```

2. **Add lexer recognition** in `lexer.py`:

```python
def tokenize(self):
    # ...
    if self.current_char == '<':
        if self.peek() == '=' and self.peek(2) == '>':
            # Spaceship operator <=>
            self.advance()  # <
            self.advance()  # =
            self.advance()  # >
            self.tokens.append(Token(TokenType.SPACESHIP, '<=>'))
            continue
```

3. **Handle in parser** at appropriate precedence level.

4. **Generate code** in `codegen.py`.

### 9.3 Adding a New Expression Type

Example: Adding tuple literals `(1, 2, 3)`:

1. Add AST node:

```python
@dataclass
class TupleLiteral(Expression):
    elements: List[Expression] = field(default_factory=list)
```

2. Parse in `parser.py`:

```python
def parse_primary(self):
    if self.match(TokenType.LPAREN):
        self.advance()
        # Check if it's a tuple
        elements = self.parse_expression_list()
        self.expect(TokenType.RPAREN)
        return TupleLiteral(elements=elements)
```

3. Generate in `codegen.py`:

```python
def gen_TupleLiteral(self, node: TupleLiteral) -> str:
    elements = [self.generate(e) for e in node.elements]
    if len(elements) == 1:
        return f"({elements[0]},)"  # Single element tuple
    return f"({', '.join(elements)})"
```

---

## 10. Testing

### 10.1 Unit Test Structure

```
tests/
├── __init__.py
├── test_lexer.py
├── test_parser.py
├── test_codegen.py
├── test_transpiler.py
└── test_integration.py
```

### 10.2 Example Tests

```python
# tests/test_lexer.py
import pytest
from src.pylite.lexer import Lexer
from src.pylite.tokens import TokenType

class TestLexer:
    def test_variable_declaration(self):
        lexer = Lexer("let x = 10")
        tokens = lexer.tokenize()
        
        assert tokens[0].type == TokenType.LET
        assert tokens[1].type == TokenType.IDENTIFIER
        assert tokens[1].value == "x"
        assert tokens[2].type == TokenType.ASSIGN
        assert tokens[3].type == TokenType.INTEGER
        assert tokens[3].value == 10
    
    def test_string_literal(self):
        lexer = Lexer('"hello world"')
        tokens = lexer.tokenize()
        
        assert tokens[0].type == TokenType.STRING
        assert tokens[0].value == "hello world"
```

```python
# tests/test_transpiler.py
import pytest
from src.pylite.transpiler import Transpiler

class TestTranspiler:
    def setup_method(self):
        self.transpiler = Transpiler()
    
    def test_variable_declaration(self):
        result = self.transpiler.transpile("let x = 10")
        assert result.strip() == "x = 10"
    
    def test_function_declaration(self):
        code = """
fn add(a, b) {
    return a + b
}
"""
        result = self.transpiler.transpile(code)
        assert "def add(a, b):" in result
        assert "return (a + b)" in result
```

### 10.3 Running Tests

```bash
# Run all tests
python -m pytest tests/

# Run with coverage
python -m pytest --cov=src/pylite tests/

# Run specific test file
python -m pytest tests/test_lexer.py

# Run specific test
python -m pytest tests/test_lexer.py::TestLexer::test_variable_declaration
```

---

## 11. Debugging

### 11.1 Debug Mode

Enable debug mode to see the compilation pipeline:

```bash
python main.py code.pl -d
```

Output:
```
=== TOKENS ===
  Token(LET, 'let', line=1, col=1)
  Token(IDENTIFIER, 'x', line=1, col=5)
  ...

=== AST ===
  Program:
    VariableDeclaration:
      name: x
      value: NumberLiteral(10)

=== GENERATED PYTHON ===
x = 10
```

### 11.2 Common Issues

**Lexer Issues:**
- Unexpected character errors → check character handling
- String not terminated → check string parsing

**Parser Issues:**
- Unexpected token → check grammar rules
- Missing expected token → check statement/expression parsing

**Code Gen Issues:**
- No generator for node type → add missing gen_* method
- Incorrect indentation → check indent_level management

### 11.3 Adding Debug Output

```python
# In parser
def parse_statement(self):
    if self.debug:
        print(f"Parsing statement, current token: {self.current_token}")
    # ...

# In code generator
def generate(self, node):
    if self.debug:
        print(f"Generating: {type(node).__name__}")
    # ...
```

---

## 12. Best Practices

### 12.1 Code Organization

- Keep each compiler phase in its own module
- Use dataclasses for AST nodes
- Handle errors at each phase with specific exception types
- Maintain clear separation between lexing, parsing, and code generation

### 12.2 Error Messages

Provide helpful error messages:

```python
# Good
raise ParserError(
    f"Expected '{expected}', got '{actual}' in function declaration",
    token
)

# Bad
raise ParserError("Syntax error", token)
```

### 12.3 Testing Strategy

- Unit test each phase independently
- Integration test complete transpilation
- Test edge cases (empty input, large files, deeply nested structures)
- Test error conditions

### 12.4 Performance

- Avoid backtracking in the parser when possible
- Use efficient string building in code generator
- Consider caching for repeated operations

---

## Quick Reference

### Adding a Feature Checklist

1. [ ] Add token type (if new keyword/operator)
2. [ ] Update lexer to recognize token
3. [ ] Add AST node class
4. [ ] Implement parser method
5. [ ] Implement code generator method
6. [ ] Add to safe builtins (if needed for execution)
7. [ ] Write unit tests
8. [ ] Update documentation

### File Locations

| Component | File |
|-----------|------|
| Token types | `src/pylite/tokens.py` |
| Lexer | `src/pylite/lexer.py` |
| AST nodes | `src/pylite/ast_nodes.py` |
| Parser | `src/pylite/parser.py` |
| Code generator | `src/pylite/codegen.py` |
| Transpiler | `src/pylite/transpiler.py` |
| CLI | `src/pylite/cli.py` |

---

<p align="center">
Happy hacking! 
</p>
