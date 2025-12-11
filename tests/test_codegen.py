"""
Unit tests for the PyLite Code Generator
"""
import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.pylite.lexer import Lexer
from src.pylite.parser import Parser
from src.pylite.codegen import CodeGenerator


def generate(source: str) -> str:
    """Helper to generate Python code from PyLite source"""
    lexer = Lexer(source)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    ast = parser.parse()
    generator = CodeGenerator()
    return generator.generate(ast)


class TestCodeGenBasics:
    """Test basic code generation"""
    
    def test_empty_program(self):
        """Test generating from empty program"""
        result = generate("")
        assert result == ""
    
    def test_variable_declaration(self):
        """Test variable declaration generation"""
        result = generate("let x = 10")
        assert "x = 10" in result
    
    def test_const_declaration(self):
        """Test const declaration generation"""
        result = generate("const PI = 3.14")
        assert "PI = 3.14" in result


class TestCodeGenLiterals:
    """Test literal code generation"""
    
    def test_integer_literal(self):
        """Test integer literal"""
        result = generate("let x = 42")
        assert "42" in result
    
    def test_float_literal(self):
        """Test float literal"""
        result = generate("let x = 3.14")
        assert "3.14" in result
    
    def test_string_literal(self):
        """Test string literal"""
        result = generate('let x = "hello"')
        assert '"hello"' in result
    
    def test_boolean_true(self):
        """Test true becomes True"""
        result = generate("let x = true")
        assert "True" in result
    
    def test_boolean_false(self):
        """Test false becomes False"""
        result = generate("let x = false")
        assert "False" in result
    
    def test_none_literal(self):
        """Test none becomes None"""
        result = generate("let x = none")
        assert "None" in result
    
    def test_fstring(self):
        """Test f-string generation"""
        result = generate('let msg = f"Hello, {name}!"')
        assert 'f"Hello, {name}!"' in result


class TestCodeGenOperations:
    """Test operation code generation"""
    
    def test_binary_addition(self):
        """Test addition"""
        result = generate("let x = 1 + 2")
        assert "1" in result and "+" in result and "2" in result
    
    def test_binary_subtraction(self):
        """Test subtraction"""
        result = generate("let x = 5 - 3")
        assert "-" in result
    
    def test_binary_multiplication(self):
        """Test multiplication"""
        result = generate("let x = 2 * 3")
        assert "*" in result
    
    def test_binary_division(self):
        """Test division"""
        result = generate("let x = 10 / 2")
        assert "/" in result
    
    def test_binary_power(self):
        """Test power"""
        result = generate("let x = 2 ** 3")
        assert "**" in result
    
    def test_comparison(self):
        """Test comparison operators"""
        result = generate("let x = a > b")
        assert ">" in result
    
    def test_logical_and(self):
        """Test logical and"""
        result = generate("let x = a and b")
        assert "and" in result
    
    def test_logical_or(self):
        """Test logical or"""
        result = generate("let x = a or b")
        assert "or" in result
    
    def test_logical_not(self):
        """Test logical not"""
        result = generate("let x = not a")
        assert "not" in result


class TestCodeGenFunctions:
    """Test function code generation"""
    
    def test_simple_function(self):
        """Test simple function"""
        result = generate("""
fn greet() {
    print("Hello")
}
""")
        assert "def greet():" in result
    
    def test_function_with_params(self):
        """Test function with parameters"""
        result = generate("""
fn add(a, b) {
    return a + b
}
""")
        assert "def add(a, b):" in result
        assert "return" in result
    
    def test_function_with_default_params(self):
        """Test function with default parameters"""
        result = generate("""
fn greet(name = "World") {
    print(name)
}
""")
        assert 'def greet(name="World"):' in result or "name='World'" in result or 'name = "World"' in result
    
    def test_init_becomes_dunder_init(self):
        """Test init method becomes __init__"""
        result = generate("""
class Test {
    fn init(self) {
        self.x = 1
    }
}
""")
        assert "__init__" in result
    
    def test_async_function(self):
        """Test async function"""
        result = generate("""
async fn fetch() {
    return data
}
""")
        assert "async def fetch():" in result


class TestCodeGenControlFlow:
    """Test control flow code generation"""
    
    def test_if_statement(self):
        """Test if statement"""
        result = generate("""
if x > 10 {
    print("big")
}
""")
        assert "if" in result
        assert ":" in result
    
    def test_if_else(self):
        """Test if-else"""
        result = generate("""
if x > 10 {
    print("big")
} else {
    print("small")
}
""")
        assert "if" in result
        assert "else:" in result
    
    def test_if_elif_else(self):
        """Test if-elif-else"""
        result = generate("""
if x > 10 {
    print("big")
} elif x > 5 {
    print("medium")
} else {
    print("small")
}
""")
        assert "if" in result
        assert "elif" in result
        assert "else:" in result
    
    def test_for_loop(self):
        """Test for loop"""
        result = generate("""
for i in items {
    print(i)
}
""")
        assert "for i in" in result
    
    def test_while_loop(self):
        """Test while loop"""
        result = generate("""
while x > 0 {
    x -= 1
}
""")
        assert "while" in result
    
    def test_break_statement(self):
        """Test break"""
        result = generate("""
for i in items {
    break
}
""")
        assert "break" in result
    
    def test_continue_statement(self):
        """Test continue"""
        result = generate("""
for i in items {
    continue
}
""")
        assert "continue" in result


class TestCodeGenClasses:
    """Test class code generation"""
    
    def test_simple_class(self):
        """Test simple class"""
        result = generate("""
class Animal {
    fn init(self, name) {
        self.name = name
    }
}
""")
        assert "class Animal:" in result
        assert "__init__" in result
    
    def test_class_inheritance(self):
        """Test class with inheritance"""
        result = generate("""
class Dog : Animal {
    fn bark(self) {
        print("Woof!")
    }
}
""")
        assert "class Dog(Animal):" in result
    
    def test_method_definition(self):
        """Test method in class"""
        result = generate("""
class Calc {
    fn add(self, x, y) {
        return x + y
    }
}
""")
        assert "def add(self, x, y):" in result


class TestCodeGenDataStructures:
    """Test data structure code generation"""
    
    def test_list_literal(self):
        """Test list literal"""
        result = generate("let items = [1, 2, 3]")
        assert "[1, 2, 3]" in result
    
    def test_empty_list(self):
        """Test empty list"""
        result = generate("let items = []")
        assert "[]" in result
    
    def test_dict_literal(self):
        """Test dict literal"""
        result = generate('let obj = {"a": 1}')
        assert '"a"' in result or "'a'" in result
    
    def test_set_literal(self):
        """Test set literal"""
        result = generate("let items = {1, 2, 3}")
        assert "{1, 2, 3}" in result


class TestCodeGenAdvanced:
    """Test advanced feature code generation"""
    
    def test_lambda(self):
        """Test lambda expression"""
        result = generate("let double = |x| x * 2")
        assert "lambda" in result
    
    def test_list_comprehension(self):
        """Test list comprehension"""
        result = generate("let squares = [x ** 2 for x in items]")
        assert "for" in result and "in" in result
    
    def test_ternary(self):
        """Test ternary expression"""
        result = generate('let status = "adult" if age >= 18 else "minor"')
        assert "if" in result and "else" in result
    
    def test_try_except(self):
        """Test try-except"""
        result = generate("""
try {
    risky()
} except {
    handle()
}
""")
        assert "try:" in result
        assert "except" in result
    
    def test_try_except_finally(self):
        """Test try-except-finally"""
        result = generate("""
try {
    risky()
} except {
    handle()
} finally {
    cleanup()
}
""")
        assert "finally:" in result
    
    def test_raise(self):
        """Test raise statement"""
        result = generate('raise ValueError("error")')
        assert "raise" in result
    
    def test_match_case(self):
        """Test match/case"""
        result = generate("""
match value {
    case 1 {
        print("one")
    }
    default {
        print("other")
    }
}
""")
        assert "match" in result
        assert "case" in result
    
    def test_with_statement(self):
        """Test with statement"""
        result = generate("""
with open("file.txt") as f {
    print(f)
}
""")
        assert "with" in result
        assert "as f:" in result
    
    def test_decorator(self):
        """Test decorator"""
        result = generate("""
@decorator
fn my_func() {
    pass
}
""")
        assert "@decorator" in result


class TestCodeGenSpecialCases:
    """Test special case handling"""
    
    def test_new_keyword_removed(self):
        """Test 'new' keyword is handled (class instantiation)"""
        result = generate("let dog = new Dog()")
        assert "Dog()" in result
    
    def test_print_statement(self):
        """Test print statement"""
        result = generate('print("hello")')
        assert 'print("hello")' in result
    
    def test_multiple_statements(self):
        """Test multiple statements"""
        result = generate("""
let x = 1
let y = 2
let z = x + y
""")
        assert "x = 1" in result
        assert "y = 2" in result


class TestCodeGenIndentation:
    """Test proper indentation in generated code"""
    
    def test_nested_if(self):
        """Test nested if statements have proper indentation"""
        result = generate("""
if a {
    if b {
        print("nested")
    }
}
""")
        lines = result.strip().split('\n')
        nested_if = [l for l in lines if 'if b' in l]
        assert len(nested_if) == 1
        assert nested_if[0].startswith("    ")
    
    def test_function_body_indented(self):
        """Test function body is indented"""
        result = generate("""
fn test() {
    let x = 1
    return x
}
""")
        lines = result.strip().split('\n')
        body_lines = [l for l in lines if 'x = 1' in l or 'return' in l]
        for line in body_lines:
            assert line.startswith("    ")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
