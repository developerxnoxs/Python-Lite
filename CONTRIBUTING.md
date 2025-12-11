# Contributing to PyLite

Thank you for your interest in contributing to PyLite! This document provides guidelines and instructions for contributing.

---

## Table of Contents

1. [Code of Conduct](#code-of-conduct)
2. [Getting Started](#getting-started)
3. [Development Setup](#development-setup)
4. [Making Changes](#making-changes)
5. [Coding Standards](#coding-standards)
6. [Testing](#testing)
7. [Documentation](#documentation)
8. [Submitting Changes](#submitting-changes)
9. [Issue Guidelines](#issue-guidelines)

---

## Code of Conduct

By participating in this project, you agree to:

- Be respectful and inclusive
- Welcome newcomers and help them get started
- Focus on constructive feedback
- Accept different viewpoints gracefully

---

## Getting Started

### Prerequisites

- Python 3.8 or higher
- Git
- A text editor or IDE (VS Code, PyCharm, etc.)

### Fork and Clone

1. Fork the repository on GitHub
2. Clone your fork:

```bash
git clone https://github.com/YOUR_USERNAME/pylite.git
cd pylite
```

3. Add the upstream remote:

```bash
git remote add upstream https://github.com/original/pylite.git
```

---

## Development Setup

### Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -e ".[dev]"
```

Or if no dev dependencies are defined:

```bash
pip install pytest pytest-cov black mypy
```

### Verify Setup

```bash
# Run the transpiler
python main.py examples/hello.pl -r

# Run tests
python -m pytest tests/

# Check types
python -m mypy src/
```

---

## Making Changes

### Create a Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/issue-description
```

### Branch Naming Conventions

- `feature/` - New features
- `fix/` - Bug fixes
- `docs/` - Documentation changes
- `refactor/` - Code refactoring
- `test/` - Test additions or fixes

### Keep Updated

```bash
git fetch upstream
git rebase upstream/main
```

---

## Coding Standards

### Python Style

We follow PEP 8 with some modifications:

```python
# Good
def calculate_sum(numbers: List[int]) -> int:
    """Calculate the sum of numbers."""
    return sum(numbers)

# Avoid
def calc(n):
    return sum(n)
```

### Formatting

Use Black for code formatting:

```bash
black src/ tests/
```

### Type Hints

Use type hints for function signatures:

```python
from typing import List, Optional, Dict

def process_tokens(tokens: List[Token]) -> Optional[ASTNode]:
    ...

def create_mapping(items: List[str]) -> Dict[str, int]:
    ...
```

### Docstrings

Use docstrings for modules, classes, and functions:

```python
def tokenize(self) -> List[Token]:
    """
    Tokenize the source code into a list of tokens.
    
    Returns:
        List[Token]: A list of Token objects representing the source code.
    
    Raises:
        LexerError: If an invalid character is encountered.
    
    Example:
        >>> lexer = Lexer("let x = 10")
        >>> tokens = lexer.tokenize()
        >>> len(tokens)
        5
    """
    ...
```

### Naming Conventions

| Type | Convention | Example |
|------|------------|---------|
| Classes | PascalCase | `CodeGenerator`, `ASTNode` |
| Functions | snake_case | `parse_statement`, `generate_code` |
| Variables | snake_case | `token_list`, `current_char` |
| Constants | UPPER_SNAKE | `MAX_SIZE`, `DEFAULT_INDENT` |
| Private | _leading_underscore | `_parse_expression` |

---

## Testing

### Writing Tests

Place tests in the `tests/` directory:

```python
# tests/test_lexer.py
import pytest
from src.pylite.lexer import Lexer
from src.pylite.tokens import TokenType

class TestLexer:
    def test_tokenize_integer(self):
        """Test tokenizing integer literals."""
        lexer = Lexer("42")
        tokens = lexer.tokenize()
        
        assert len(tokens) == 2  # INTEGER + EOF
        assert tokens[0].type == TokenType.INTEGER
        assert tokens[0].value == 42
    
    def test_tokenize_invalid_character(self):
        """Test that invalid characters raise LexerError."""
        lexer = Lexer("let x = @invalid")
        
        with pytest.raises(LexerError):
            lexer.tokenize()
```

### Test Organization

```
tests/
├── __init__.py
├── test_lexer.py          # Lexer unit tests
├── test_parser.py         # Parser unit tests
├── test_codegen.py        # Code generator unit tests
├── test_transpiler.py     # Integration tests
├── test_cli.py            # CLI tests
└── fixtures/              # Test fixtures
    ├── valid_programs/
    └── invalid_programs/
```

### Running Tests

```bash
# Run all tests
python -m pytest tests/

# Run with coverage
python -m pytest --cov=src/pylite tests/

# Run specific test file
python -m pytest tests/test_lexer.py

# Run tests matching pattern
python -m pytest -k "test_parse"

# Verbose output
python -m pytest -v tests/
```

### Coverage Requirements

- New code should have at least 80% test coverage
- Critical paths (lexer, parser, codegen) should have 90%+ coverage

---

## Documentation

### Updating Documentation

When adding features, update:

1. **README.md** - If it affects usage
2. **docs/LANGUAGE_REFERENCE.md** - For syntax changes
3. **docs/DEVELOPER_GUIDE.md** - For internal changes
4. **docs/API_REFERENCE.md** - For API changes
5. **Docstrings** - For code documentation

### Documentation Style

- Use clear, simple language
- Include code examples
- Keep examples runnable and tested

### Example Documentation

```markdown
### New Feature: Tuple Literals

PyLite now supports tuple literals:

​```pylite
let point = (1, 2, 3)
let single = (1,)  # Single-element tuple
​```

This transpiles to:

​```python
point = (1, 2, 3)
single = (1,)
​```
```

---

## Submitting Changes

### Before Submitting

1. **Format code**: `black src/ tests/`
2. **Run tests**: `python -m pytest tests/`
3. **Check types**: `python -m mypy src/`
4. **Update docs** if needed

### Commit Messages

Follow conventional commits:

```
type(scope): description

[optional body]

[optional footer]
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `refactor`: Code refactoring
- `test`: Tests
- `chore`: Maintenance

Examples:

```
feat(lexer): add support for tuple literals

fix(parser): handle empty function body correctly

docs(readme): update installation instructions

test(codegen): add tests for match statement generation
```

### Pull Request Process

1. **Create PR** with clear title and description
2. **Fill out template** (if provided)
3. **Link issues** being addressed
4. **Wait for review** and address feedback
5. **Squash commits** if requested

### PR Description Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Refactoring

## Related Issues
Fixes #123

## Testing Done
- [ ] Unit tests added/updated
- [ ] Integration tests pass
- [ ] Manual testing performed

## Checklist
- [ ] Code follows style guidelines
- [ ] Tests pass
- [ ] Documentation updated
```

---

## Issue Guidelines

### Bug Reports

When reporting bugs, include:

1. **Description**: What went wrong
2. **Steps to Reproduce**: How to trigger the bug
3. **Expected Behavior**: What should happen
4. **Actual Behavior**: What actually happens
5. **Environment**: Python version, OS, etc.
6. **Code Sample**: Minimal reproducible example

Example:

```markdown
## Bug Description
Parser fails on empty function body

## Steps to Reproduce
```pylite
fn empty() {
}
```

## Expected
Should transpile to `def empty(): pass`

## Actual
Raises ParserError: "Expected statement"

## Environment
- Python 3.9.7
- macOS 12.0
- PyLite 2.0.0
```

### Feature Requests

When requesting features, include:

1. **Description**: What you want
2. **Use Case**: Why it's useful
3. **Proposed Syntax**: How it might look
4. **Examples**: Code samples

Example:

```markdown
## Feature Request
Support for generator functions

## Use Case
Enable lazy evaluation for large data processing

## Proposed Syntax
```pylite
fn* numbers() {
    yield 1
    yield 2
    yield 3
}
```

## Expected Output
```python
def numbers():
    yield 1
    yield 2
    yield 3
```
```

---

## Development Workflow

### Adding a New Feature

1. **Open Issue** - Discuss the feature first
2. **Create Branch** - `feature/your-feature`
3. **Implement** - Follow the checklist:
   - [ ] Add token type (if new syntax)
   - [ ] Update lexer
   - [ ] Add AST node
   - [ ] Update parser
   - [ ] Update code generator
   - [ ] Add tests
   - [ ] Update documentation
4. **Test** - Ensure all tests pass
5. **Submit PR** - Request review

### Fixing a Bug

1. **Confirm Bug** - Reproduce it
2. **Create Branch** - `fix/issue-description`
3. **Write Test** - Test that fails with the bug
4. **Fix Bug** - Make the test pass
5. **Verify** - Ensure no regressions
6. **Submit PR** - Link to issue

---

## Questions?

- Open an issue for discussion
- Check existing issues and PRs
- Read the documentation

Thank you for contributing to PyLite!
