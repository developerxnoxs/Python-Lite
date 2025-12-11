"""
Integration tests for the PyLite Transpiler
"""
import pytest
import sys
import os
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.pylite.transpiler import Transpiler, TranspileError


class TestTranspilerBasics:
    """Test basic transpiler functionality"""
    
    def setup_method(self):
        """Setup transpiler for each test"""
        self.transpiler = Transpiler()
    
    def test_create_transpiler(self):
        """Test transpiler creation"""
        t = Transpiler()
        assert t is not None
    
    def test_create_transpiler_debug(self):
        """Test transpiler creation with debug mode"""
        t = Transpiler(debug=True)
        assert t.debug == True
    
    def test_transpile_empty(self):
        """Test transpiling empty source"""
        result = self.transpiler.transpile("")
        assert result == ""
    
    def test_transpile_simple(self):
        """Test simple transpilation"""
        result = self.transpiler.transpile("let x = 10")
        assert "x = 10" in result


class TestTranspilerVariables:
    """Test variable transpilation"""
    
    def setup_method(self):
        self.transpiler = Transpiler()
    
    def test_let_variable(self):
        """Test let variable"""
        result = self.transpiler.transpile("let x = 10")
        assert "x = 10" in result
    
    def test_const_variable(self):
        """Test const variable"""
        result = self.transpiler.transpile("const PI = 3.14")
        assert "PI = 3.14" in result
    
    def test_string_variable(self):
        """Test string variable"""
        result = self.transpiler.transpile('let name = "Alice"')
        assert 'name = "Alice"' in result
    
    def test_multiple_variables(self):
        """Test multiple variables"""
        result = self.transpiler.transpile("""
let x = 1
let y = 2
let z = 3
""")
        assert "x = 1" in result
        assert "y = 2" in result
        assert "z = 3" in result


class TestTranspilerFunctions:
    """Test function transpilation"""
    
    def setup_method(self):
        self.transpiler = Transpiler()
    
    def test_simple_function(self):
        """Test simple function"""
        result = self.transpiler.transpile("""
fn greet() {
    print("Hello")
}
""")
        assert "def greet():" in result
    
    def test_function_with_params(self):
        """Test function with parameters"""
        result = self.transpiler.transpile("""
fn add(a, b) {
    return a + b
}
""")
        assert "def add(a, b):" in result
        assert "return" in result
    
    def test_function_with_defaults(self):
        """Test function with default parameters"""
        result = self.transpiler.transpile("""
fn greet(name = "World") {
    print(name)
}
""")
        assert "def greet(" in result
    
    def test_async_function(self):
        """Test async function"""
        result = self.transpiler.transpile("""
async fn fetch_data() {
    return data
}
""")
        assert "async def fetch_data():" in result


class TestTranspilerClasses:
    """Test class transpilation"""
    
    def setup_method(self):
        self.transpiler = Transpiler()
    
    def test_simple_class(self):
        """Test simple class"""
        result = self.transpiler.transpile("""
class Animal {
    fn init(self, name) {
        self.name = name
    }
}
""")
        assert "class Animal:" in result
        assert "__init__" in result
    
    def test_class_inheritance(self):
        """Test class inheritance"""
        result = self.transpiler.transpile("""
class Dog : Animal {
    fn bark(self) {
        print("Woof!")
    }
}
""")
        assert "class Dog(Animal):" in result


class TestTranspilerControlFlow:
    """Test control flow transpilation"""
    
    def setup_method(self):
        self.transpiler = Transpiler()
    
    def test_if_statement(self):
        """Test if statement"""
        result = self.transpiler.transpile("""
if x > 10 {
    print("big")
}
""")
        assert "if" in result
    
    def test_if_else(self):
        """Test if-else"""
        result = self.transpiler.transpile("""
if x > 10 {
    print("big")
} else {
    print("small")
}
""")
        assert "else:" in result
    
    def test_for_loop(self):
        """Test for loop"""
        result = self.transpiler.transpile("""
for i in range(10) {
    print(i)
}
""")
        assert "for i in" in result
    
    def test_while_loop(self):
        """Test while loop"""
        result = self.transpiler.transpile("""
while x > 0 {
    x -= 1
}
""")
        assert "while" in result


class TestTranspilerAdvanced:
    """Test advanced feature transpilation"""
    
    def setup_method(self):
        self.transpiler = Transpiler()
    
    def test_lambda(self):
        """Test lambda"""
        result = self.transpiler.transpile("let double = |x| x * 2")
        assert "lambda" in result
    
    def test_list_comprehension(self):
        """Test list comprehension"""
        result = self.transpiler.transpile("let squares = [x ** 2 for x in range(10)]")
        assert "[" in result and "for" in result
    
    def test_fstring(self):
        """Test f-string"""
        result = self.transpiler.transpile('let msg = f"Hello, {name}!"')
        assert 'f"Hello' in result
    
    def test_ternary(self):
        """Test ternary expression"""
        result = self.transpiler.transpile('let status = "yes" if x else "no"')
        assert "if" in result and "else" in result
    
    def test_try_except(self):
        """Test try-except"""
        result = self.transpiler.transpile("""
try {
    risky()
} except {
    handle()
}
""")
        assert "try:" in result
        assert "except" in result
    
    def test_match_case(self):
        """Test match/case"""
        result = self.transpiler.transpile("""
match value {
    case 1 {
        print("one")
    }
}
""")
        assert "match" in result
        assert "case" in result
    
    def test_decorator(self):
        """Test decorator"""
        result = self.transpiler.transpile("""
@decorator
fn my_func() {
    pass
}
""")
        assert "@decorator" in result


class TestTranspilerFile:
    """Test file-based transpilation"""
    
    def setup_method(self):
        self.transpiler = Transpiler()
    
    def test_transpile_file_read(self):
        """Test reading and transpiling a file"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.pl', delete=False) as f:
            f.write('let x = 10\nprint(x)')
            temp_path = f.name
        
        try:
            result = self.transpiler.transpile_file(temp_path)
            assert "x = 10" in result
        finally:
            os.unlink(temp_path)
    
    def test_transpile_file_write(self):
        """Test transpiling to output file"""
        with tempfile.NamedTemporaryFile(mode='w', suffix='.pl', delete=False) as f:
            f.write('let x = 10')
            input_path = f.name
        
        output_path = input_path.replace('.pl', '.py')
        
        try:
            self.transpiler.transpile_file(input_path, output_path)
            
            with open(output_path, 'r') as f:
                content = f.read()
            
            assert "x = 10" in content
        finally:
            os.unlink(input_path)
            if os.path.exists(output_path):
                os.unlink(output_path)


class TestTranspilerErrors:
    """Test error handling"""
    
    def setup_method(self):
        self.transpiler = Transpiler()
    
    def test_unterminated_string_error(self):
        """Test unterminated string raises error"""
        with pytest.raises(TranspileError):
            self.transpiler.transpile('"unterminated')
    
    def test_error_message_contains_info(self):
        """Test error message is informative"""
        try:
            self.transpiler.transpile('"unterminated')
        except TranspileError as e:
            assert "Lexer Error" in str(e.message) or "Error" in str(e.message)


class TestTranspilerComplete:
    """Test complete program transpilation"""
    
    def setup_method(self):
        self.transpiler = Transpiler()
    
    def test_complete_program(self):
        """Test transpiling a complete program"""
        source = '''
class Calculator {
    fn init(self) {
        self.value = 0
    }
    
    fn add(self, x) {
        self.value += x
        return self.value
    }
    
    fn subtract(self, x) {
        self.value -= x
        return self.value
    }
}

let calc = new Calculator()
print(calc.add(10))
print(calc.subtract(3))
'''
        result = self.transpiler.transpile(source)
        
        assert "class Calculator:" in result
        assert "__init__" in result
        assert "def add(self, x):" in result
        assert "def subtract(self, x):" in result
        assert "Calculator()" in result
    
    def test_hello_world(self):
        """Test hello world program"""
        result = self.transpiler.transpile('print("Hello, World!")')
        assert 'print("Hello, World!")' in result
    
    def test_fibonacci(self):
        """Test fibonacci function"""
        source = '''
fn fibonacci(n) {
    if n <= 1 {
        return n
    }
    return fibonacci(n - 1) + fibonacci(n - 2)
}
'''
        result = self.transpiler.transpile(source)
        
        assert "def fibonacci(n):" in result
        assert "return" in result


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
