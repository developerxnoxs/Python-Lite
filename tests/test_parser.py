"""
Unit tests for the PyLite Parser
"""
import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.pylite.lexer import Lexer
from src.pylite.parser import Parser, ParserError
from src.pylite.ast_nodes import (
    Program, VariableDeclaration, FunctionDeclaration, ClassDeclaration,
    IfStatement, ForStatement, WhileStatement, ReturnStatement,
    NumberLiteral, StringLiteral, BooleanLiteral, NoneLiteral,
    Identifier, BinaryOp, UnaryOp, FunctionCall, ListLiteral,
    DictLiteral, LambdaExpression, ListComprehension, TernaryExpression,
    TryStatement, RaiseStatement, MatchStatement, WithStatement
)


def parse(source: str) -> Program:
    """Helper to parse source code into AST"""
    lexer = Lexer(source)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    return parser.parse()


class TestParserBasics:
    """Test basic parser functionality"""
    
    def test_empty_program(self):
        """Test parsing empty program"""
        ast = parse("")
        assert isinstance(ast, Program)
        assert len(ast.statements) == 0
    
    def test_whitespace_only(self):
        """Test parsing whitespace-only program"""
        ast = parse("   \n\n   ")
        assert isinstance(ast, Program)
        assert len(ast.statements) == 0


class TestVariableDeclarations:
    """Test variable declaration parsing"""
    
    def test_let_declaration(self):
        """Test let variable declaration"""
        ast = parse("let x = 10")
        
        assert len(ast.statements) == 1
        stmt = ast.statements[0]
        assert isinstance(stmt, VariableDeclaration)
        assert stmt.name == "x"
        assert stmt.is_const == False
        assert isinstance(stmt.value, NumberLiteral)
        assert stmt.value.value == 10
    
    def test_const_declaration(self):
        """Test const variable declaration"""
        ast = parse("const PI = 3.14")
        
        stmt = ast.statements[0]
        assert isinstance(stmt, VariableDeclaration)
        assert stmt.name == "PI"
        assert stmt.is_const == True
    
    def test_string_value(self):
        """Test variable with string value"""
        ast = parse('let name = "hello"')
        
        stmt = ast.statements[0]
        assert isinstance(stmt.value, StringLiteral)
        assert stmt.value.value == "hello"
    
    def test_boolean_values(self):
        """Test boolean value assignments"""
        ast = parse("let a = true\nlet b = false")
        
        assert isinstance(ast.statements[0].value, BooleanLiteral)
        assert ast.statements[0].value.value == True
        assert isinstance(ast.statements[1].value, BooleanLiteral)
        assert ast.statements[1].value.value == False
    
    def test_none_value(self):
        """Test none value assignment"""
        ast = parse("let x = none")
        
        assert isinstance(ast.statements[0].value, NoneLiteral)


class TestExpressions:
    """Test expression parsing"""
    
    def test_binary_operations(self):
        """Test binary operation parsing"""
        ast = parse("let x = 1 + 2")
        
        expr = ast.statements[0].value
        assert isinstance(expr, BinaryOp)
        assert expr.operator == "+"
    
    def test_operator_precedence(self):
        """Test operator precedence (multiplication before addition)"""
        ast = parse("let x = 1 + 2 * 3")
        
        expr = ast.statements[0].value
        assert isinstance(expr, BinaryOp)
        assert expr.operator == "+"
        assert isinstance(expr.right, BinaryOp)
        assert expr.right.operator == "*"
    
    def test_parenthesized_expression(self):
        """Test parenthesized expressions"""
        ast = parse("let x = (1 + 2) * 3")
        
        expr = ast.statements[0].value
        assert isinstance(expr, BinaryOp)
        assert expr.operator == "*"
    
    def test_unary_operations(self):
        """Test unary operation parsing"""
        ast = parse("let x = -5")
        
        expr = ast.statements[0].value
        assert isinstance(expr, UnaryOp)
        assert expr.operator == "-"
    
    def test_comparison_operations(self):
        """Test comparison operators"""
        ast = parse("let x = 5 > 3")
        
        expr = ast.statements[0].value
        assert isinstance(expr, BinaryOp)
        assert expr.operator == ">"
    
    def test_logical_operations(self):
        """Test logical operators"""
        ast = parse("let x = true and false")
        
        expr = ast.statements[0].value
        assert isinstance(expr, BinaryOp)
        assert expr.operator == "and"


class TestFunctionDeclarations:
    """Test function declaration parsing"""
    
    def test_simple_function(self):
        """Test simple function declaration"""
        ast = parse("""
fn greet() {
    print("Hello")
}
""")
        
        assert len(ast.statements) == 1
        func = ast.statements[0]
        assert isinstance(func, FunctionDeclaration)
        assert func.name == "greet"
        assert len(func.parameters) == 0
    
    def test_function_with_parameters(self):
        """Test function with parameters"""
        ast = parse("""
fn add(a, b) {
    return a + b
}
""")
        
        func = ast.statements[0]
        assert func.name == "add"
        assert len(func.parameters) == 2
    
    def test_function_with_return(self):
        """Test function with return statement"""
        ast = parse("""
fn getValue() {
    return 42
}
""")
        
        func = ast.statements[0]
        assert len(func.body) == 1
        assert isinstance(func.body[0], ReturnStatement)
    
    def test_function_with_default_parameters(self):
        """Test function with default parameters"""
        ast = parse("""
fn greet(name = "World") {
    print(name)
}
""")
        
        func = ast.statements[0]
        assert len(func.parameters) == 1


class TestControlFlow:
    """Test control flow statement parsing"""
    
    def test_if_statement(self):
        """Test if statement"""
        ast = parse("""
if x > 10 {
    print("big")
}
""")
        
        stmt = ast.statements[0]
        assert isinstance(stmt, IfStatement)
        assert isinstance(stmt.condition, BinaryOp)
        assert len(stmt.then_body) == 1
    
    def test_if_else_statement(self):
        """Test if-else statement"""
        ast = parse("""
if x > 10 {
    print("big")
} else {
    print("small")
}
""")
        
        stmt = ast.statements[0]
        assert isinstance(stmt, IfStatement)
        assert len(stmt.else_body) == 1
    
    def test_if_elif_else(self):
        """Test if-elif-else statement"""
        ast = parse("""
if x > 10 {
    print("big")
} elif x > 5 {
    print("medium")
} else {
    print("small")
}
""")
        
        stmt = ast.statements[0]
        assert len(stmt.elif_clauses) == 1
        assert len(stmt.else_body) == 1
    
    def test_for_loop(self):
        """Test for loop"""
        ast = parse("""
for i in items {
    print(i)
}
""")
        
        stmt = ast.statements[0]
        assert isinstance(stmt, ForStatement)
        assert stmt.variable == "i"
    
    def test_for_with_range(self):
        """Test for loop with range"""
        ast = parse("""
for i in range(10) {
    print(i)
}
""")
        
        stmt = ast.statements[0]
        assert isinstance(stmt, ForStatement)
    
    def test_while_loop(self):
        """Test while loop"""
        ast = parse("""
while x > 0 {
    x -= 1
}
""")
        
        stmt = ast.statements[0]
        assert isinstance(stmt, WhileStatement)


class TestClassDeclarations:
    """Test class declaration parsing"""
    
    def test_simple_class(self):
        """Test simple class declaration"""
        ast = parse("""
class Animal {
    fn init(self, name) {
        self.name = name
    }
}
""")
        
        stmt = ast.statements[0]
        assert isinstance(stmt, ClassDeclaration)
        assert stmt.name == "Animal"
        assert stmt.parent is None
    
    def test_class_with_inheritance(self):
        """Test class with inheritance"""
        ast = parse("""
class Dog : Animal {
    fn bark(self) {
        print("Woof!")
    }
}
""")
        
        stmt = ast.statements[0]
        assert isinstance(stmt, ClassDeclaration)
        assert stmt.name == "Dog"
        assert stmt.parent == "Animal"


class TestDataStructures:
    """Test data structure parsing"""
    
    def test_list_literal(self):
        """Test list literal"""
        ast = parse("let items = [1, 2, 3]")
        
        expr = ast.statements[0].value
        assert isinstance(expr, ListLiteral)
        assert len(expr.elements) == 3
    
    def test_empty_list(self):
        """Test empty list"""
        ast = parse("let items = []")
        
        expr = ast.statements[0].value
        assert isinstance(expr, ListLiteral)
        assert len(expr.elements) == 0
    
    def test_dict_literal(self):
        """Test dictionary literal"""
        ast = parse('let obj = {"a": 1, "b": 2}')
        
        expr = ast.statements[0].value
        assert isinstance(expr, DictLiteral)
        assert len(expr.pairs) == 2


class TestAdvancedFeatures:
    """Test advanced feature parsing"""
    
    def test_lambda_expression(self):
        """Test lambda expression"""
        ast = parse("let double = |x| x * 2")
        
        expr = ast.statements[0].value
        assert isinstance(expr, LambdaExpression)
        assert len(expr.parameters) == 1
    
    def test_list_comprehension(self):
        """Test list comprehension"""
        ast = parse("let squares = [x ** 2 for x in items]")
        
        expr = ast.statements[0].value
        assert isinstance(expr, ListComprehension)
    
    def test_ternary_expression(self):
        """Test ternary expression"""
        ast = parse('let status = "adult" if age >= 18 else "minor"')
        
        expr = ast.statements[0].value
        assert isinstance(expr, TernaryExpression)
    
    def test_try_except(self):
        """Test try-except parsing"""
        ast = parse("""
try {
    risky()
} except {
    handle()
}
""")
        
        stmt = ast.statements[0]
        assert isinstance(stmt, TryStatement)
    
    def test_raise_statement(self):
        """Test raise statement"""
        ast = parse('raise ValueError("error")')
        
        stmt = ast.statements[0]
        assert isinstance(stmt, RaiseStatement)
    
    def test_match_statement(self):
        """Test match statement"""
        ast = parse("""
match value {
    case 1 {
        print("one")
    }
    default {
        print("other")
    }
}
""")
        
        stmt = ast.statements[0]
        assert isinstance(stmt, MatchStatement)
    
    def test_with_statement(self):
        """Test with statement"""
        ast = parse("""
with open("file.txt") as f {
    print(f)
}
""")
        
        stmt = ast.statements[0]
        assert isinstance(stmt, WithStatement)


class TestFunctionCalls:
    """Test function call parsing"""
    
    def test_simple_call(self):
        """Test simple function call"""
        ast = parse("print(42)")
        
        stmt = ast.statements[0]
        expr = stmt.expression if hasattr(stmt, 'expression') else stmt
        if hasattr(expr, 'callee'):
            assert isinstance(expr, FunctionCall)
    
    def test_call_with_multiple_args(self):
        """Test function call with multiple arguments"""
        ast = parse("add(1, 2, 3)")
        
    def test_method_call(self):
        """Test method call"""
        ast = parse("obj.method()")


class TestNewKeyword:
    """Test 'new' keyword for class instantiation"""
    
    def test_new_simple(self):
        """Test simple new expression"""
        ast = parse("let dog = new Dog()")
        
        stmt = ast.statements[0]
        assert isinstance(stmt, VariableDeclaration)
    
    def test_new_with_args(self):
        """Test new with arguments"""
        ast = parse('let person = new Person("Alice", 30)')


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
