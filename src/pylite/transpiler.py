"""
Main Transpiler class for PyLite language
"""
from typing import Optional
from .lexer import Lexer, LexerError
from .parser import Parser, ParserError
from .codegen import CodeGenerator, CodeGeneratorError


class TranspileError(Exception):
    def __init__(self, message: str, source_error: Optional[Exception] = None):
        self.message = message
        self.source_error = source_error
        super().__init__(message)


class Transpiler:
    def __init__(self, debug: bool = False):
        self.debug = debug
    
    def transpile(self, source: str) -> str:
        try:
            lexer = Lexer(source)
            tokens = lexer.tokenize()
            
            if self.debug:
                print("=== TOKENS ===")
                for token in tokens:
                    print(f"  {token}")
                print()
            
            parser = Parser(tokens)
            ast = parser.parse()
            
            if self.debug:
                print("=== AST ===")
                self._print_ast(ast)
                print()
            
            generator = CodeGenerator()
            python_code = generator.generate(ast)
            
            if self.debug:
                print("=== GENERATED PYTHON CODE ===")
                print(python_code)
                print()
            
            return python_code
            
        except LexerError as e:
            raise TranspileError(f"Lexer Error: {e.message}", e)
        except ParserError as e:
            raise TranspileError(f"Parser Error: {e.message}", e)
        except CodeGeneratorError as e:
            raise TranspileError(f"Code Generation Error: {e.message}", e)
    
    def transpile_file(self, input_path: str, output_path: Optional[str] = None) -> str:
        with open(input_path, 'r', encoding='utf-8') as f:
            source = f.read()
        
        python_code = self.transpile(source)
        
        if output_path:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(python_code)
        
        return python_code
    
    def _print_ast(self, node, indent: int = 0):
        prefix = "  " * indent
        node_name = type(node).__name__
        
        if hasattr(node, '__dataclass_fields__'):
            print(f"{prefix}{node_name}:")
            for field_name in node.__dataclass_fields__:
                if field_name in ('line', 'column'):
                    continue
                value = getattr(node, field_name)
                if isinstance(value, list):
                    print(f"{prefix}  {field_name}:")
                    for item in value:
                        if hasattr(item, '__dataclass_fields__'):
                            self._print_ast(item, indent + 2)
                        elif isinstance(item, tuple):
                            print(f"{prefix}    tuple:")
                            for t_item in item:
                                if hasattr(t_item, '__dataclass_fields__'):
                                    self._print_ast(t_item, indent + 3)
                                else:
                                    print(f"{prefix}      {t_item}")
                        else:
                            print(f"{prefix}    {item}")
                elif hasattr(value, '__dataclass_fields__'):
                    print(f"{prefix}  {field_name}:")
                    self._print_ast(value, indent + 2)
                else:
                    print(f"{prefix}  {field_name}: {repr(value)}")
        else:
            print(f"{prefix}{node_name}: {node}")
