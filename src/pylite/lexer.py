"""
Lexer for PyLite language - tokenizes source code into tokens
"""
import re
from typing import List, Optional, Tuple
from .tokens import Token, TokenType, KEYWORDS


class LexerError(Exception):
    def __init__(self, message: str, line: int, column: int):
        self.message = message
        self.line = line
        self.column = column
        super().__init__(f"Lexer Error at line {line}, column {column}: {message}")


class Lexer:
    def __init__(self, source: str):
        self.source = source
        self.pos = 0
        self.line = 1
        self.column = 1
        self.tokens: List[Token] = []
    
    @property
    def current_char(self) -> Optional[str]:
        if self.pos >= len(self.source):
            return None
        return self.source[self.pos]
    
    def peek(self, offset: int = 1) -> Optional[str]:
        pos = self.pos + offset
        if pos >= len(self.source):
            return None
        return self.source[pos]
    
    def advance(self) -> Optional[str]:
        char = self.current_char
        self.pos += 1
        if char == '\n':
            self.line += 1
            self.column = 1
        else:
            self.column += 1
        return char
    
    def skip_whitespace(self):
        while self.current_char is not None and self.current_char in ' \t\r':
            self.advance()
    
    def skip_comment(self):
        if self.current_char == '#':
            while self.current_char is not None and self.current_char != '\n':
                self.advance()
    
    def read_string(self) -> Token:
        quote_char = self.current_char
        start_line = self.line
        start_column = self.column
        self.advance()
        
        value = ""
        while self.current_char is not None and self.current_char != quote_char:
            if self.current_char == '\\':
                self.advance()
                escape_chars = {
                    'n': '\n',
                    't': '\t',
                    'r': '\r',
                    '\\': '\\',
                    '"': '"',
                    "'": "'"
                }
                if self.current_char in escape_chars:
                    value += escape_chars[self.current_char]
                else:
                    value += self.current_char if self.current_char else ''
                self.advance()
            else:
                value += self.current_char
                self.advance()
        
        if self.current_char is None:
            raise LexerError("Unterminated string literal", start_line, start_column)
        
        self.advance()
        return Token(TokenType.STRING, value, start_line, start_column)
    
    def read_fstring(self) -> Token:
        start_line = self.line
        start_column = self.column
        self.advance()
        
        if self.current_char not in '"\'':
            raise LexerError("Expected string after 'f'", start_line, start_column)
        
        quote_char = self.current_char
        self.advance()
        
        parts: List[Tuple[str, any]] = []
        current_text = ""
        
        while self.current_char is not None and self.current_char != quote_char:
            if self.current_char == '{':
                if self.peek() == '{':
                    current_text += '{'
                    self.advance()
                    self.advance()
                else:
                    if current_text:
                        parts.append(('text', current_text))
                        current_text = ""
                    self.advance()
                    expr = ""
                    brace_count = 1
                    while self.current_char is not None and brace_count > 0:
                        if self.current_char == '{':
                            brace_count += 1
                        elif self.current_char == '}':
                            brace_count -= 1
                            if brace_count == 0:
                                break
                        expr += self.current_char
                        self.advance()
                    if self.current_char != '}':
                        raise LexerError("Unterminated f-string expression", start_line, start_column)
                    self.advance()
                    parts.append(('expr', expr.strip()))
            elif self.current_char == '}':
                if self.peek() == '}':
                    current_text += '}'
                    self.advance()
                    self.advance()
                else:
                    raise LexerError("Single '}' in f-string", start_line, start_column)
            elif self.current_char == '\\':
                self.advance()
                escape_chars = {
                    'n': '\n',
                    't': '\t',
                    'r': '\r',
                    '\\': '\\',
                    '"': '"',
                    "'": "'"
                }
                if self.current_char in escape_chars:
                    current_text += escape_chars[self.current_char]
                else:
                    current_text += self.current_char if self.current_char else ''
                self.advance()
            else:
                current_text += self.current_char
                self.advance()
        
        if self.current_char is None:
            raise LexerError("Unterminated f-string", start_line, start_column)
        
        if current_text:
            parts.append(('text', current_text))
        
        self.advance()
        return Token(TokenType.FSTRING, parts, start_line, start_column)
    
    def read_number(self) -> Token:
        start_line = self.line
        start_column = self.column
        value = ""
        is_float = False
        
        while self.current_char is not None and (self.current_char.isdigit() or self.current_char == '.'):
            if self.current_char == '.':
                if is_float:
                    break
                if self.peek() and self.peek().isdigit():
                    is_float = True
                else:
                    break
            value += self.current_char
            self.advance()
        
        if is_float:
            return Token(TokenType.FLOAT, float(value), start_line, start_column)
        return Token(TokenType.INTEGER, int(value), start_line, start_column)
    
    def read_identifier(self) -> Token:
        start_line = self.line
        start_column = self.column
        value = ""
        
        while self.current_char is not None and (self.current_char.isalnum() or self.current_char == '_'):
            value += self.current_char
            self.advance()
        
        if value == 'f' and self.current_char in '"\'':
            self.pos -= 1
            self.column -= 1
            return self.read_fstring()
        
        token_type = KEYWORDS.get(value, TokenType.IDENTIFIER)
        return Token(token_type, value, start_line, start_column)
    
    def make_token(self, token_type: TokenType, value: any = None) -> Token:
        token = Token(token_type, value or token_type.name, self.line, self.column)
        self.advance()
        return token
    
    def tokenize(self) -> List[Token]:
        self.tokens = []
        
        while self.current_char is not None:
            self.skip_whitespace()
            
            if self.current_char is None:
                break
            
            if self.current_char == '#':
                self.skip_comment()
                continue
            
            if self.current_char == '\n':
                self.tokens.append(Token(TokenType.NEWLINE, '\\n', self.line, self.column))
                self.advance()
                continue
            
            if self.current_char in '"\'':
                self.tokens.append(self.read_string())
                continue
            
            if self.current_char.isdigit():
                self.tokens.append(self.read_number())
                continue
            
            if self.current_char.isalpha() or self.current_char == '_':
                self.tokens.append(self.read_identifier())
                continue
            
            start_line = self.line
            start_column = self.column
            
            if self.current_char == '+':
                if self.peek() == '=':
                    self.advance()
                    self.tokens.append(Token(TokenType.PLUS_ASSIGN, '+=', start_line, start_column))
                    self.advance()
                else:
                    self.tokens.append(self.make_token(TokenType.PLUS, '+'))
                continue
            
            if self.current_char == '-':
                if self.peek() == '>':
                    self.advance()
                    self.tokens.append(Token(TokenType.ARROW, '->', start_line, start_column))
                    self.advance()
                elif self.peek() == '=':
                    self.advance()
                    self.tokens.append(Token(TokenType.MINUS_ASSIGN, '-=', start_line, start_column))
                    self.advance()
                else:
                    self.tokens.append(self.make_token(TokenType.MINUS, '-'))
                continue
            
            if self.current_char == '*':
                if self.peek() == '*':
                    self.advance()
                    self.tokens.append(Token(TokenType.POWER, '**', start_line, start_column))
                    self.advance()
                elif self.peek() == '=':
                    self.advance()
                    self.tokens.append(Token(TokenType.MULTIPLY_ASSIGN, '*=', start_line, start_column))
                    self.advance()
                else:
                    self.tokens.append(self.make_token(TokenType.MULTIPLY, '*'))
                continue
            
            if self.current_char == '/':
                if self.peek() == '/':
                    self.advance()
                    self.tokens.append(Token(TokenType.FLOOR_DIV, '//', start_line, start_column))
                    self.advance()
                elif self.peek() == '=':
                    self.advance()
                    self.tokens.append(Token(TokenType.DIVIDE_ASSIGN, '/=', start_line, start_column))
                    self.advance()
                else:
                    self.tokens.append(self.make_token(TokenType.DIVIDE, '/'))
                continue
            
            if self.current_char == '%':
                self.tokens.append(self.make_token(TokenType.MODULO, '%'))
                continue
            
            if self.current_char == '=':
                if self.peek() == '=':
                    self.advance()
                    self.tokens.append(Token(TokenType.EQ, '==', start_line, start_column))
                    self.advance()
                else:
                    self.tokens.append(self.make_token(TokenType.ASSIGN, '='))
                continue
            
            if self.current_char == '!':
                if self.peek() == '=':
                    self.advance()
                    self.tokens.append(Token(TokenType.NEQ, '!=', start_line, start_column))
                    self.advance()
                else:
                    raise LexerError(f"Unexpected character '!'", self.line, self.column)
                continue
            
            if self.current_char == '<':
                if self.peek() == '=':
                    self.advance()
                    self.tokens.append(Token(TokenType.LTE, '<=', start_line, start_column))
                    self.advance()
                else:
                    self.tokens.append(self.make_token(TokenType.LT, '<'))
                continue
            
            if self.current_char == '>':
                if self.peek() == '=':
                    self.advance()
                    self.tokens.append(Token(TokenType.GTE, '>=', start_line, start_column))
                    self.advance()
                else:
                    self.tokens.append(self.make_token(TokenType.GT, '>'))
                continue
            
            if self.current_char == ':':
                if self.peek() == '=':
                    self.advance()
                    self.tokens.append(Token(TokenType.WALRUS, ':=', start_line, start_column))
                    self.advance()
                else:
                    self.tokens.append(self.make_token(TokenType.COLON, ':'))
                continue
            
            if self.current_char == '(':
                self.tokens.append(self.make_token(TokenType.LPAREN, '('))
                continue
            
            if self.current_char == ')':
                self.tokens.append(self.make_token(TokenType.RPAREN, ')'))
                continue
            
            if self.current_char == '{':
                self.tokens.append(self.make_token(TokenType.LBRACE, '{'))
                continue
            
            if self.current_char == '}':
                self.tokens.append(self.make_token(TokenType.RBRACE, '}'))
                continue
            
            if self.current_char == '[':
                self.tokens.append(self.make_token(TokenType.LBRACKET, '['))
                continue
            
            if self.current_char == ']':
                self.tokens.append(self.make_token(TokenType.RBRACKET, ']'))
                continue
            
            if self.current_char == ',':
                self.tokens.append(self.make_token(TokenType.COMMA, ','))
                continue
            
            if self.current_char == ';':
                self.tokens.append(self.make_token(TokenType.SEMICOLON, ';'))
                continue
            
            if self.current_char == '.':
                self.tokens.append(self.make_token(TokenType.DOT, '.'))
                continue
            
            if self.current_char == '|':
                self.tokens.append(self.make_token(TokenType.PIPE, '|'))
                continue
            
            if self.current_char == '@':
                self.tokens.append(self.make_token(TokenType.AT, '@'))
                continue
            
            raise LexerError(f"Unexpected character '{self.current_char}'", self.line, self.column)
        
        self.tokens.append(Token(TokenType.EOF, None, self.line, self.column))
        return self.tokens
