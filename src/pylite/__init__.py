"""
PyLite - A simplified programming language that transpiles to Python

PyLite is a modern programming language that compiles to Python,
similar to how TypeScript compiles to JavaScript. It offers:

- Curly brace syntax instead of indentation
- Modern variable declarations (let/const)
- Lambda expressions with pipe syntax
- Pattern matching (match/case)
- And many more features!

Usage:
    from src.pylite import Transpiler
    
    transpiler = Transpiler()
    python_code = transpiler.transpile('let x = 10')
"""

__version__ = "2.0.0"
__author__ = "PyLite Team"

from .lexer import Lexer
from .parser import Parser
from .codegen import CodeGenerator
from .transpiler import Transpiler

__all__ = ["Lexer", "Parser", "CodeGenerator", "Transpiler", "__version__"]
