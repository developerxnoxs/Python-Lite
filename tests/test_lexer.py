"""
Unit tests for the PyLite Lexer
"""
import pytest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.pylite.lexer import Lexer, LexerError
from src.pylite.tokens import TokenType


class TestLexerBasics:
    """Test basic lexer functionality"""
    
    def test_empty_source(self):
        """Test tokenizing empty source"""
        lexer = Lexer("")
        tokens = lexer.tokenize()
        assert len(tokens) == 1
        assert tokens[0].type == TokenType.EOF
    
    def test_whitespace_only(self):
        """Test tokenizing whitespace-only source"""
        lexer = Lexer("   \t\t   ")
        tokens = lexer.tokenize()
        assert len(tokens) == 1
        assert tokens[0].type == TokenType.EOF
    
    def test_comments(self):
        """Test that comments are skipped"""
        lexer = Lexer("# This is a comment\nlet x = 10")
        tokens = lexer.tokenize()
        token_types = [t.type for t in tokens]
        assert TokenType.COMMENT not in token_types
        assert TokenType.LET in token_types


class TestLexerLiterals:
    """Test lexer literal recognition"""
    
    def test_integer_literal(self):
        """Test tokenizing integer literals"""
        lexer = Lexer("42")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.INTEGER
        assert tokens[0].value == 42
    
    def test_negative_integer(self):
        """Test tokenizing negative integers"""
        lexer = Lexer("-42")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.MINUS
        assert tokens[1].type == TokenType.INTEGER
        assert tokens[1].value == 42
    
    def test_float_literal(self):
        """Test tokenizing float literals"""
        lexer = Lexer("3.14159")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.FLOAT
        assert tokens[0].value == 3.14159
    
    def test_string_double_quotes(self):
        """Test tokenizing double-quoted strings"""
        lexer = Lexer('"hello world"')
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.STRING
        assert tokens[0].value == "hello world"
    
    def test_string_single_quotes(self):
        """Test tokenizing single-quoted strings"""
        lexer = Lexer("'hello world'")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.STRING
        assert tokens[0].value == "hello world"
    
    def test_string_escape_sequences(self):
        """Test escape sequences in strings"""
        lexer = Lexer('"line1\\nline2\\ttab"')
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.STRING
        assert tokens[0].value == "line1\nline2\ttab"
    
    def test_fstring(self):
        """Test tokenizing f-strings"""
        lexer = Lexer('f"Hello, {name}!"')
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.FSTRING


class TestLexerKeywords:
    """Test keyword recognition"""
    
    def test_let_keyword(self):
        """Test 'let' keyword"""
        lexer = Lexer("let")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.LET
    
    def test_const_keyword(self):
        """Test 'const' keyword"""
        lexer = Lexer("const")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.CONST
    
    def test_fn_keyword(self):
        """Test 'fn' keyword"""
        lexer = Lexer("fn")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.FN
    
    def test_if_elif_else(self):
        """Test if/elif/else keywords"""
        lexer = Lexer("if elif else")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.IF
        assert tokens[1].type == TokenType.ELIF
        assert tokens[2].type == TokenType.ELSE
    
    def test_loop_keywords(self):
        """Test loop keywords"""
        lexer = Lexer("for while break continue in")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.FOR
        assert tokens[1].type == TokenType.WHILE
        assert tokens[2].type == TokenType.BREAK
        assert tokens[3].type == TokenType.CONTINUE
        assert tokens[4].type == TokenType.IN
    
    def test_class_keywords(self):
        """Test class-related keywords"""
        lexer = Lexer("class new self")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.CLASS
        assert tokens[1].type == TokenType.NEW
        assert tokens[2].type == TokenType.SELF
    
    def test_boolean_keywords(self):
        """Test boolean keywords"""
        lexer = Lexer("true false none")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.TRUE
        assert tokens[1].type == TokenType.FALSE
        assert tokens[2].type == TokenType.NONE
    
    def test_logical_keywords(self):
        """Test logical operator keywords"""
        lexer = Lexer("and or not")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.AND
        assert tokens[1].type == TokenType.OR
        assert tokens[2].type == TokenType.NOT
    
    def test_error_handling_keywords(self):
        """Test error handling keywords"""
        lexer = Lexer("try except finally raise")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.TRY
        assert tokens[1].type == TokenType.EXCEPT
        assert tokens[2].type == TokenType.FINALLY
        assert tokens[3].type == TokenType.RAISE
    
    def test_match_case_keywords(self):
        """Test match/case keywords"""
        lexer = Lexer("match case default")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.MATCH
        assert tokens[1].type == TokenType.CASE
        assert tokens[2].type == TokenType.DEFAULT
    
    def test_async_await_keywords(self):
        """Test async/await keywords"""
        lexer = Lexer("async await")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.ASYNC
        assert tokens[1].type == TokenType.AWAIT


class TestLexerOperators:
    """Test operator recognition"""
    
    def test_arithmetic_operators(self):
        """Test arithmetic operators"""
        lexer = Lexer("+ - * / % ** //")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.PLUS
        assert tokens[1].type == TokenType.MINUS
        assert tokens[2].type == TokenType.MULTIPLY
        assert tokens[3].type == TokenType.DIVIDE
        assert tokens[4].type == TokenType.MODULO
        assert tokens[5].type == TokenType.POWER
        assert tokens[6].type == TokenType.FLOOR_DIV
    
    def test_comparison_operators(self):
        """Test comparison operators"""
        lexer = Lexer("== != < > <= >=")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.EQ
        assert tokens[1].type == TokenType.NEQ
        assert tokens[2].type == TokenType.LT
        assert tokens[3].type == TokenType.GT
        assert tokens[4].type == TokenType.LTE
        assert tokens[5].type == TokenType.GTE
    
    def test_assignment_operators(self):
        """Test assignment operators"""
        lexer = Lexer("= += -= *= /=")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.ASSIGN
        assert tokens[1].type == TokenType.PLUS_ASSIGN
        assert tokens[2].type == TokenType.MINUS_ASSIGN
        assert tokens[3].type == TokenType.MULTIPLY_ASSIGN
        assert tokens[4].type == TokenType.DIVIDE_ASSIGN
    
    def test_walrus_operator(self):
        """Test walrus operator :="""
        lexer = Lexer(":=")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.WALRUS


class TestLexerPunctuation:
    """Test punctuation recognition"""
    
    def test_braces_and_brackets(self):
        """Test braces and brackets"""
        lexer = Lexer("( ) { } [ ]")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.LPAREN
        assert tokens[1].type == TokenType.RPAREN
        assert tokens[2].type == TokenType.LBRACE
        assert tokens[3].type == TokenType.RBRACE
        assert tokens[4].type == TokenType.LBRACKET
        assert tokens[5].type == TokenType.RBRACKET
    
    def test_other_punctuation(self):
        """Test other punctuation marks"""
        lexer = Lexer(", : ; . @")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.COMMA
        assert tokens[1].type == TokenType.COLON
        assert tokens[2].type == TokenType.SEMICOLON
        assert tokens[3].type == TokenType.DOT
        assert tokens[4].type == TokenType.AT


class TestLexerIdentifiers:
    """Test identifier recognition"""
    
    def test_simple_identifier(self):
        """Test simple identifiers"""
        lexer = Lexer("myVariable")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.IDENTIFIER
        assert tokens[0].value == "myVariable"
    
    def test_underscore_identifier(self):
        """Test identifiers starting with underscore"""
        lexer = Lexer("_private __dunder__")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.IDENTIFIER
        assert tokens[0].value == "_private"
        assert tokens[1].type == TokenType.IDENTIFIER
        assert tokens[1].value == "__dunder__"
    
    def test_identifier_with_numbers(self):
        """Test identifiers containing numbers"""
        lexer = Lexer("user123 item_2")
        tokens = lexer.tokenize()
        assert tokens[0].type == TokenType.IDENTIFIER
        assert tokens[0].value == "user123"
        assert tokens[1].type == TokenType.IDENTIFIER
        assert tokens[1].value == "item_2"


class TestLexerComplexExpressions:
    """Test complex expression tokenization"""
    
    def test_variable_declaration(self):
        """Test variable declaration tokenization"""
        lexer = Lexer("let x = 10")
        tokens = lexer.tokenize()
        
        assert tokens[0].type == TokenType.LET
        assert tokens[1].type == TokenType.IDENTIFIER
        assert tokens[1].value == "x"
        assert tokens[2].type == TokenType.ASSIGN
        assert tokens[3].type == TokenType.INTEGER
        assert tokens[3].value == 10
    
    def test_function_declaration(self):
        """Test function declaration tokenization"""
        lexer = Lexer("fn add(a, b) { return a + b }")
        tokens = lexer.tokenize()
        
        types = [t.type for t in tokens]
        assert TokenType.FN in types
        assert TokenType.IDENTIFIER in types
        assert TokenType.LPAREN in types
        assert TokenType.RPAREN in types
        assert TokenType.LBRACE in types
        assert TokenType.RBRACE in types
        assert TokenType.RETURN in types
        assert TokenType.PLUS in types
    
    def test_lambda_expression(self):
        """Test lambda expression tokenization"""
        lexer = Lexer("|x| x * 2")
        tokens = lexer.tokenize()
        
        assert tokens[0].type == TokenType.PIPE
        assert tokens[1].type == TokenType.IDENTIFIER
        assert tokens[2].type == TokenType.PIPE


class TestLexerLineTracking:
    """Test line and column tracking"""
    
    def test_line_numbers(self):
        """Test line number tracking"""
        lexer = Lexer("let x = 1\nlet y = 2\nlet z = 3")
        tokens = lexer.tokenize()
        
        lines = {1: [], 2: [], 3: []}
        for token in tokens:
            if token.line in lines:
                lines[token.line].append(token)
        
        assert len(lines[1]) > 0
        assert len(lines[2]) > 0
        assert len(lines[3]) > 0


class TestLexerErrors:
    """Test lexer error handling"""
    
    def test_unterminated_string(self):
        """Test that unterminated strings raise error"""
        lexer = Lexer('"unterminated string')
        with pytest.raises(LexerError):
            lexer.tokenize()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
