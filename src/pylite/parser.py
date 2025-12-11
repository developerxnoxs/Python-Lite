"""
Parser for PyLite language - builds AST from tokens
"""
from typing import List, Optional, Callable, Union
from .tokens import Token, TokenType
from .ast_nodes import *


class ParserError(Exception):
    def __init__(self, message: str, token: Token):
        self.message = message
        self.token = token
        super().__init__(f"Parser Error at line {token.line}, column {token.column}: {message}")


class Parser:
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0
    
    @property
    def current_token(self) -> Token:
        if self.pos >= len(self.tokens):
            return self.tokens[-1]
        return self.tokens[self.pos]
    
    def peek(self, offset: int = 1) -> Token:
        pos = self.pos + offset
        if pos >= len(self.tokens):
            return self.tokens[-1]
        return self.tokens[pos]
    
    def advance(self) -> Token:
        token = self.current_token
        self.pos += 1
        return token
    
    def expect(self, token_type: TokenType) -> Token:
        if self.current_token.type != token_type:
            raise ParserError(
                f"Expected {token_type.name}, got {self.current_token.type.name}",
                self.current_token
            )
        return self.advance()
    
    def match(self, *token_types: TokenType) -> bool:
        return self.current_token.type in token_types
    
    def skip_newlines(self):
        while self.match(TokenType.NEWLINE):
            self.advance()
    
    def parse(self) -> Program:
        program = Program(statements=[], line=1, column=1)
        
        self.skip_newlines()
        
        while not self.match(TokenType.EOF):
            stmt = self.parse_statement()
            if stmt:
                program.statements.append(stmt)
            self.skip_newlines()
        
        return program
    
    def parse_statement(self) -> Optional[Statement]:
        self.skip_newlines()
        
        if self.match(TokenType.EOF):
            return None
        
        decorators = []
        while self.match(TokenType.AT):
            decorators.append(self.parse_decorator())
            self.skip_newlines()
        
        if self.match(TokenType.LET, TokenType.CONST):
            return self.parse_variable_declaration()
        
        if self.match(TokenType.FN):
            return self.parse_function_declaration(decorators)
        
        if self.match(TokenType.ASYNC):
            return self.parse_async_function_declaration(decorators)
        
        if self.match(TokenType.RETURN):
            return self.parse_return_statement()
        
        if self.match(TokenType.IF):
            return self.parse_if_statement()
        
        if self.match(TokenType.WHILE):
            return self.parse_while_statement()
        
        if self.match(TokenType.FOR):
            return self.parse_for_statement()
        
        if self.match(TokenType.BREAK):
            token = self.advance()
            return BreakStatement(line=token.line, column=token.column)
        
        if self.match(TokenType.CONTINUE):
            token = self.advance()
            return ContinueStatement(line=token.line, column=token.column)
        
        if self.match(TokenType.PRINT):
            return self.parse_print_statement()
        
        if self.match(TokenType.CLASS):
            return self.parse_class_declaration(decorators)
        
        if self.match(TokenType.IMPORT):
            return self.parse_import_statement()
        
        if self.match(TokenType.FROM):
            return self.parse_from_import_statement()
        
        if self.match(TokenType.TRY):
            return self.parse_try_statement()
        
        if self.match(TokenType.RAISE):
            return self.parse_raise_statement()
        
        if self.match(TokenType.MATCH):
            return self.parse_match_statement()
        
        if self.match(TokenType.WITH):
            return self.parse_with_statement()
        
        return self.parse_expression_or_assignment()
    
    def parse_decorator(self) -> Expression:
        self.advance()
        expr = self.parse_postfix()
        return expr
    
    def parse_variable_declaration(self) -> VariableDeclaration:
        is_const = self.current_token.type == TokenType.CONST
        token = self.advance()
        
        name_token = self.expect(TokenType.IDENTIFIER)
        
        value = None
        if self.match(TokenType.ASSIGN):
            self.advance()
            value = self.parse_expression()
        
        return VariableDeclaration(
            name=name_token.value,
            value=value,
            is_const=is_const,
            line=token.line,
            column=token.column
        )
    
    def parse_function_declaration(self, decorators: List[Expression] = None) -> FunctionDeclaration:
        if decorators is None:
            decorators = []
        token = self.advance()
        
        name_token = self.expect(TokenType.IDENTIFIER)
        self.expect(TokenType.LPAREN)
        
        parameters = self.parse_parameters()
        
        self.expect(TokenType.RPAREN)
        
        return_type = None
        if self.match(TokenType.ARROW):
            self.advance()
            return_type = self.expect(TokenType.IDENTIFIER).value
        
        self.expect(TokenType.LBRACE)
        body = self.parse_block()
        self.expect(TokenType.RBRACE)
        
        return FunctionDeclaration(
            name=name_token.value,
            parameters=parameters,
            body=body,
            return_type=return_type,
            decorators=decorators,
            line=token.line,
            column=token.column
        )
    
    def parse_async_function_declaration(self, decorators: List[Expression] = None) -> FunctionDeclaration:
        if decorators is None:
            decorators = []
        token = self.advance()
        self.expect(TokenType.FN)
        
        name_token = self.expect(TokenType.IDENTIFIER)
        self.expect(TokenType.LPAREN)
        
        parameters = self.parse_parameters()
        
        self.expect(TokenType.RPAREN)
        
        return_type = None
        if self.match(TokenType.ARROW):
            self.advance()
            return_type = self.expect(TokenType.IDENTIFIER).value
        
        self.expect(TokenType.LBRACE)
        body = self.parse_block()
        self.expect(TokenType.RBRACE)
        
        return FunctionDeclaration(
            name=name_token.value,
            parameters=parameters,
            body=body,
            return_type=return_type,
            decorators=decorators,
            is_async=True,
            line=token.line,
            column=token.column
        )
    
    def parse_parameters(self) -> List[Union[str, Parameter]]:
        parameters = []
        
        if self.match(TokenType.RPAREN):
            return parameters
        
        param = self.parse_parameter()
        parameters.append(param)
        
        while self.match(TokenType.COMMA):
            self.advance()
            if self.match(TokenType.RPAREN):
                break
            param = self.parse_parameter()
            parameters.append(param)
        
        return parameters
    
    def parse_parameter(self) -> Union[str, Parameter]:
        is_args = False
        is_kwargs = False
        
        if self.match(TokenType.MULTIPLY):
            self.advance()
            if self.match(TokenType.MULTIPLY):
                self.advance()
                is_kwargs = True
            else:
                is_args = True
        
        if self.match(TokenType.IDENTIFIER, TokenType.SELF):
            name_token = self.advance()
            name = name_token.value
            
            default_value = None
            if self.match(TokenType.ASSIGN):
                self.advance()
                default_value = self.parse_expression()
            
            if default_value is not None or is_args or is_kwargs:
                return Parameter(name=name, default_value=default_value, is_args=is_args, is_kwargs=is_kwargs)
            return name
        
        raise ParserError("Expected parameter name", self.current_token)
    
    def parse_block(self) -> List[Statement]:
        statements = []
        self.skip_newlines()
        
        while not self.match(TokenType.RBRACE, TokenType.EOF):
            stmt = self.parse_statement()
            if stmt:
                statements.append(stmt)
            self.skip_newlines()
        
        return statements
    
    def parse_return_statement(self) -> ReturnStatement:
        token = self.advance()
        
        value = None
        if not self.match(TokenType.NEWLINE, TokenType.RBRACE, TokenType.EOF):
            value = self.parse_expression()
        
        return ReturnStatement(value=value, line=token.line, column=token.column)
    
    def parse_if_statement(self) -> IfStatement:
        token = self.advance()
        
        condition = self.parse_expression()
        self.expect(TokenType.LBRACE)
        then_body = self.parse_block()
        self.expect(TokenType.RBRACE)
        
        elif_clauses = []
        else_body = []
        
        self.skip_newlines()
        
        while self.match(TokenType.ELIF):
            self.advance()
            elif_condition = self.parse_expression()
            self.expect(TokenType.LBRACE)
            elif_body = self.parse_block()
            self.expect(TokenType.RBRACE)
            elif_clauses.append((elif_condition, elif_body))
            self.skip_newlines()
        
        if self.match(TokenType.ELSE):
            self.advance()
            self.expect(TokenType.LBRACE)
            else_body = self.parse_block()
            self.expect(TokenType.RBRACE)
        
        return IfStatement(
            condition=condition,
            then_body=then_body,
            elif_clauses=elif_clauses,
            else_body=else_body,
            line=token.line,
            column=token.column
        )
    
    def parse_while_statement(self) -> WhileStatement:
        token = self.advance()
        
        condition = self.parse_expression()
        self.expect(TokenType.LBRACE)
        body = self.parse_block()
        self.expect(TokenType.RBRACE)
        
        return WhileStatement(
            condition=condition,
            body=body,
            line=token.line,
            column=token.column
        )
    
    def parse_for_statement(self) -> ForStatement:
        token = self.advance()
        
        var_token = self.expect(TokenType.IDENTIFIER)
        self.expect(TokenType.IN)
        iterable = self.parse_expression()
        self.expect(TokenType.LBRACE)
        body = self.parse_block()
        self.expect(TokenType.RBRACE)
        
        return ForStatement(
            variable=var_token.value,
            iterable=iterable,
            body=body,
            line=token.line,
            column=token.column
        )
    
    def parse_print_statement(self) -> PrintStatement:
        token = self.advance()
        
        self.expect(TokenType.LPAREN)
        arguments = []
        
        if not self.match(TokenType.RPAREN):
            arguments.append(self.parse_expression())
            while self.match(TokenType.COMMA):
                self.advance()
                arguments.append(self.parse_expression())
        
        self.expect(TokenType.RPAREN)
        
        return PrintStatement(arguments=arguments, line=token.line, column=token.column)
    
    def parse_class_declaration(self, decorators: List[Expression] = None) -> ClassDeclaration:
        if decorators is None:
            decorators = []
        token = self.advance()
        
        name_token = self.expect(TokenType.IDENTIFIER)
        
        parent = None
        if self.match(TokenType.COLON):
            self.advance()
            parent = self.expect(TokenType.IDENTIFIER).value
        
        self.expect(TokenType.LBRACE)
        body = self.parse_block()
        self.expect(TokenType.RBRACE)
        
        return ClassDeclaration(
            name=name_token.value,
            parent=parent,
            body=body,
            decorators=decorators,
            line=token.line,
            column=token.column
        )
    
    def parse_import_statement(self) -> ImportStatement:
        token = self.advance()
        
        module_token = self.expect(TokenType.IDENTIFIER)
        module = module_token.value
        
        while self.match(TokenType.DOT):
            self.advance()
            module += "." + self.expect(TokenType.IDENTIFIER).value
        
        alias = None
        if self.match(TokenType.AS):
            self.advance()
            alias = self.expect(TokenType.IDENTIFIER).value
        
        return ImportStatement(
            module=module,
            alias=alias,
            from_import=False,
            line=token.line,
            column=token.column
        )
    
    def parse_from_import_statement(self) -> ImportStatement:
        token = self.advance()
        
        module_token = self.expect(TokenType.IDENTIFIER)
        module = module_token.value
        
        while self.match(TokenType.DOT):
            self.advance()
            module += "." + self.expect(TokenType.IDENTIFIER).value
        
        self.expect(TokenType.IMPORT)
        
        names = []
        name_token = self.expect(TokenType.IDENTIFIER)
        names.append(name_token.value)
        
        while self.match(TokenType.COMMA):
            self.advance()
            name_token = self.expect(TokenType.IDENTIFIER)
            names.append(name_token.value)
        
        return ImportStatement(
            module=module,
            names=names,
            from_import=True,
            line=token.line,
            column=token.column
        )
    
    def parse_try_statement(self) -> TryStatement:
        token = self.advance()
        
        self.expect(TokenType.LBRACE)
        try_body = self.parse_block()
        self.expect(TokenType.RBRACE)
        
        except_handlers = []
        self.skip_newlines()
        
        while self.match(TokenType.EXCEPT):
            self.advance()
            
            except_type = None
            except_var = None
            
            if self.match(TokenType.IDENTIFIER):
                except_type = self.advance().value
                if self.match(TokenType.AS):
                    self.advance()
                    except_var = self.expect(TokenType.IDENTIFIER).value
            
            self.expect(TokenType.LBRACE)
            except_body = self.parse_block()
            self.expect(TokenType.RBRACE)
            
            except_handlers.append(ExceptHandler(
                except_type=except_type,
                except_var=except_var,
                body=except_body
            ))
            self.skip_newlines()
        
        finally_body = []
        
        if self.match(TokenType.FINALLY):
            self.advance()
            self.expect(TokenType.LBRACE)
            finally_body = self.parse_block()
            self.expect(TokenType.RBRACE)
        
        if except_handlers:
            first_handler = except_handlers[0]
            return TryStatement(
                try_body=try_body,
                except_handlers=except_handlers,
                except_body=first_handler.body,
                except_var=first_handler.except_var,
                except_type=first_handler.except_type,
                finally_body=finally_body,
                line=token.line,
                column=token.column
            )
        
        return TryStatement(
            try_body=try_body,
            except_handlers=except_handlers,
            finally_body=finally_body,
            line=token.line,
            column=token.column
        )
    
    def parse_raise_statement(self) -> RaiseStatement:
        token = self.advance()
        
        exception = None
        if not self.match(TokenType.NEWLINE, TokenType.RBRACE, TokenType.EOF):
            exception = self.parse_expression()
        
        return RaiseStatement(exception=exception, line=token.line, column=token.column)
    
    def parse_match_statement(self) -> MatchStatement:
        token = self.advance()
        
        subject = self.parse_expression()
        self.expect(TokenType.LBRACE)
        self.skip_newlines()
        
        cases = []
        
        while self.match(TokenType.CASE, TokenType.DEFAULT):
            if self.match(TokenType.DEFAULT):
                self.advance()
                self.expect(TokenType.LBRACE)
                body = self.parse_block()
                self.expect(TokenType.RBRACE)
                cases.append(CaseClause(
                    pattern=None,
                    body=body,
                    is_default=True
                ))
            else:
                self.advance()
                pattern = self.parse_expression()
                
                guard = None
                if self.match(TokenType.IF):
                    self.advance()
                    guard = self.parse_expression()
                
                self.expect(TokenType.LBRACE)
                body = self.parse_block()
                self.expect(TokenType.RBRACE)
                
                cases.append(CaseClause(
                    pattern=pattern,
                    guard=guard,
                    body=body,
                    is_default=False
                ))
            self.skip_newlines()
        
        self.expect(TokenType.RBRACE)
        
        return MatchStatement(
            subject=subject,
            cases=cases,
            line=token.line,
            column=token.column
        )
    
    def parse_with_statement(self) -> WithStatement:
        token = self.advance()
        
        items = []
        
        context = self.parse_expression()
        alias = None
        if self.match(TokenType.AS):
            self.advance()
            alias = self.expect(TokenType.IDENTIFIER).value
        items.append(WithItem(context=context, alias=alias))
        
        while self.match(TokenType.COMMA):
            self.advance()
            context = self.parse_expression()
            alias = None
            if self.match(TokenType.AS):
                self.advance()
                alias = self.expect(TokenType.IDENTIFIER).value
            items.append(WithItem(context=context, alias=alias))
        
        self.expect(TokenType.LBRACE)
        body = self.parse_block()
        self.expect(TokenType.RBRACE)
        
        return WithStatement(
            items=items,
            body=body,
            line=token.line,
            column=token.column
        )
    
    def parse_expression_or_assignment(self) -> Statement:
        expr = self.parse_expression()
        
        if self.match(TokenType.ASSIGN, TokenType.PLUS_ASSIGN, TokenType.MINUS_ASSIGN,
                      TokenType.MULTIPLY_ASSIGN, TokenType.DIVIDE_ASSIGN):
            operator = self.advance().value
            value = self.parse_expression()
            return Assignment(
                target=expr,
                operator=operator,
                value=value,
                line=expr.line,
                column=expr.column
            )
        
        return ExpressionStatement(expression=expr, line=expr.line, column=expr.column)
    
    def parse_expression(self) -> Expression:
        return self.parse_walrus_expression()
    
    def parse_walrus_expression(self) -> Expression:
        if self.match(TokenType.IDENTIFIER):
            if self.peek().type == TokenType.WALRUS:
                name_token = self.advance()
                self.advance()
                value = self.parse_expression()
                return WalrusExpression(
                    name=name_token.value,
                    value=value,
                    line=name_token.line,
                    column=name_token.column
                )
        
        return self.parse_ternary_expression()
    
    def parse_ternary_expression(self) -> Expression:
        expr = self.parse_or_expression()
        
        if self.match(TokenType.IF):
            self.advance()
            condition = self.parse_or_expression()
            self.expect(TokenType.ELSE)
            false_value = self.parse_ternary_expression()
            return TernaryExpression(
                condition=condition,
                true_value=expr,
                false_value=false_value,
                line=expr.line,
                column=expr.column
            )
        
        return expr
    
    def parse_or_expression(self) -> Expression:
        left = self.parse_and_expression()
        
        while self.match(TokenType.OR):
            op = self.advance()
            right = self.parse_and_expression()
            left = BinaryOp(
                left=left,
                operator="or",
                right=right,
                line=op.line,
                column=op.column
            )
        
        return left
    
    def parse_and_expression(self) -> Expression:
        left = self.parse_not_expression()
        
        while self.match(TokenType.AND):
            op = self.advance()
            right = self.parse_not_expression()
            left = BinaryOp(
                left=left,
                operator="and",
                right=right,
                line=op.line,
                column=op.column
            )
        
        return left
    
    def parse_not_expression(self) -> Expression:
        if self.match(TokenType.NOT):
            op = self.advance()
            operand = self.parse_not_expression()
            return UnaryOp(
                operator="not",
                operand=operand,
                line=op.line,
                column=op.column
            )
        
        return self.parse_comparison()
    
    def parse_comparison(self) -> Expression:
        left = self.parse_additive()
        
        while self.match(TokenType.EQ, TokenType.NEQ, TokenType.LT, TokenType.GT,
                         TokenType.LTE, TokenType.GTE, TokenType.IN):
            op = self.advance()
            right = self.parse_additive()
            
            op_map = {
                '==': '==',
                '!=': '!=',
                '<': '<',
                '>': '>',
                '<=': '<=',
                '>=': '>=',
                'in': 'in'
            }
            
            left = BinaryOp(
                left=left,
                operator=op_map.get(op.value, op.value),
                right=right,
                line=op.line,
                column=op.column
            )
        
        return left
    
    def parse_additive(self) -> Expression:
        left = self.parse_multiplicative()
        
        while self.match(TokenType.PLUS, TokenType.MINUS):
            op = self.advance()
            right = self.parse_multiplicative()
            left = BinaryOp(
                left=left,
                operator=op.value,
                right=right,
                line=op.line,
                column=op.column
            )
        
        return left
    
    def parse_multiplicative(self) -> Expression:
        left = self.parse_power()
        
        while self.match(TokenType.MULTIPLY, TokenType.DIVIDE, TokenType.MODULO, TokenType.FLOOR_DIV):
            op = self.advance()
            right = self.parse_power()
            left = BinaryOp(
                left=left,
                operator=op.value,
                right=right,
                line=op.line,
                column=op.column
            )
        
        return left
    
    def parse_power(self) -> Expression:
        left = self.parse_unary()
        
        if self.match(TokenType.POWER):
            op = self.advance()
            right = self.parse_power()
            left = BinaryOp(
                left=left,
                operator='**',
                right=right,
                line=op.line,
                column=op.column
            )
        
        return left
    
    def parse_unary(self) -> Expression:
        if self.match(TokenType.MINUS):
            op = self.advance()
            operand = self.parse_unary()
            return UnaryOp(
                operator='-',
                operand=operand,
                line=op.line,
                column=op.column
            )
        
        if self.match(TokenType.AWAIT):
            op = self.advance()
            operand = self.parse_unary()
            return AwaitExpression(
                expression=operand,
                line=op.line,
                column=op.column
            )
        
        return self.parse_postfix()
    
    def parse_postfix(self) -> Expression:
        expr = self.parse_primary()
        
        while True:
            if self.match(TokenType.LPAREN):
                self.advance()
                arguments = []
                keyword_args = []
                if not self.match(TokenType.RPAREN):
                    arg = self.parse_argument()
                    if isinstance(arg, tuple):
                        keyword_args.append(arg)
                    else:
                        arguments.append(arg)
                    while self.match(TokenType.COMMA):
                        self.advance()
                        if self.match(TokenType.RPAREN):
                            break
                        arg = self.parse_argument()
                        if isinstance(arg, tuple):
                            keyword_args.append(arg)
                        else:
                            arguments.append(arg)
                self.expect(TokenType.RPAREN)
                expr = FunctionCall(
                    callee=expr,
                    arguments=arguments,
                    keyword_args=keyword_args,
                    line=expr.line,
                    column=expr.column
                )
            elif self.match(TokenType.LBRACKET):
                self.advance()
                
                start = None
                end = None
                step = None
                is_slice = False
                
                if not self.match(TokenType.COLON):
                    start = self.parse_expression()
                
                if self.match(TokenType.COLON):
                    is_slice = True
                    self.advance()
                    
                    if not self.match(TokenType.COLON, TokenType.RBRACKET):
                        end = self.parse_expression()
                    
                    if self.match(TokenType.COLON):
                        self.advance()
                        if not self.match(TokenType.RBRACKET):
                            step = self.parse_expression()
                
                self.expect(TokenType.RBRACKET)
                
                if is_slice:
                    expr = SliceAccess(
                        object=expr,
                        start=start,
                        end=end,
                        step=step,
                        line=expr.line,
                        column=expr.column
                    )
                else:
                    expr = IndexAccess(
                        object=expr,
                        index=start,
                        line=expr.line,
                        column=expr.column
                    )
            elif self.match(TokenType.DOT):
                self.advance()
                member = self.expect(TokenType.IDENTIFIER)
                expr = MemberAccess(
                    object=expr,
                    member=member.value,
                    line=expr.line,
                    column=expr.column
                )
            else:
                break
        
        return expr
    
    def parse_argument(self):
        if self.match(TokenType.IDENTIFIER) and self.peek().type == TokenType.ASSIGN:
            name = self.advance().value
            self.advance()
            value = self.parse_expression()
            return (name, value)
        return self.parse_expression()
    
    def parse_primary(self) -> Expression:
        token = self.current_token
        
        if self.match(TokenType.INTEGER):
            self.advance()
            return NumberLiteral(value=token.value, line=token.line, column=token.column)
        
        if self.match(TokenType.FLOAT):
            self.advance()
            return NumberLiteral(value=token.value, line=token.line, column=token.column)
        
        if self.match(TokenType.STRING):
            self.advance()
            return StringLiteral(value=token.value, line=token.line, column=token.column)
        
        if self.match(TokenType.FSTRING):
            self.advance()
            return FStringLiteral(parts=token.value, line=token.line, column=token.column)
        
        if self.match(TokenType.TRUE):
            self.advance()
            return BooleanLiteral(value=True, line=token.line, column=token.column)
        
        if self.match(TokenType.FALSE):
            self.advance()
            return BooleanLiteral(value=False, line=token.line, column=token.column)
        
        if self.match(TokenType.NONE):
            self.advance()
            return NoneLiteral(line=token.line, column=token.column)
        
        if self.match(TokenType.IDENTIFIER, TokenType.SELF, TokenType.RANGE, TokenType.LEN):
            self.advance()
            return Identifier(name=token.value, line=token.line, column=token.column)
        
        if self.match(TokenType.LBRACKET):
            return self.parse_list_literal()
        
        if self.match(TokenType.LBRACE):
            return self.parse_brace_literal()
        
        if self.match(TokenType.LPAREN):
            self.advance()
            expr = self.parse_expression()
            self.expect(TokenType.RPAREN)
            return expr
        
        if self.match(TokenType.NEW):
            self.advance()
            class_name = self.expect(TokenType.IDENTIFIER)
            self.expect(TokenType.LPAREN)
            arguments = []
            if not self.match(TokenType.RPAREN):
                arguments.append(self.parse_expression())
                while self.match(TokenType.COMMA):
                    self.advance()
                    arguments.append(self.parse_expression())
            self.expect(TokenType.RPAREN)
            return FunctionCall(
                callee=Identifier(name=class_name.value, line=class_name.line, column=class_name.column),
                arguments=arguments,
                line=token.line,
                column=token.column
            )
        
        if self.match(TokenType.PIPE):
            return self.parse_lambda_expression()
        
        raise ParserError(f"Unexpected token: {token.type.name}", token)
    
    def parse_lambda_expression(self) -> LambdaExpression:
        token = self.advance()
        
        parameters = []
        if not self.match(TokenType.PIPE):
            param = self.parse_lambda_parameter()
            parameters.append(param)
            while self.match(TokenType.COMMA):
                self.advance()
                param = self.parse_lambda_parameter()
                parameters.append(param)
        
        self.expect(TokenType.PIPE)
        body = self.parse_expression()
        
        return LambdaExpression(
            parameters=parameters,
            body=body,
            line=token.line,
            column=token.column
        )
    
    def parse_lambda_parameter(self) -> Union[str, Parameter]:
        name_token = self.expect(TokenType.IDENTIFIER)
        name = name_token.value
        
        if self.match(TokenType.ASSIGN):
            self.advance()
            default_value = self.parse_or_expression()
            return Parameter(name=name, default_value=default_value)
        
        return name
    
    def parse_list_literal(self):
        token = self.advance()
        
        self.skip_newlines()
        
        if self.match(TokenType.RBRACKET):
            self.advance()
            return ListLiteral(elements=[], line=token.line, column=token.column)
        
        first_expr = self.parse_expression()
        self.skip_newlines()
        
        if self.match(TokenType.FOR):
            self.advance()
            var_token = self.expect(TokenType.IDENTIFIER)
            self.expect(TokenType.IN)
            iterable = self.parse_or_expression()
            
            condition = None
            if self.match(TokenType.IF):
                self.advance()
                condition = self.parse_or_expression()
            
            self.skip_newlines()
            self.expect(TokenType.RBRACKET)
            
            return ListComprehension(
                expression=first_expr,
                variable=var_token.value,
                iterable=iterable,
                condition=condition,
                line=token.line,
                column=token.column
            )
        
        elements = [first_expr]
        
        while self.match(TokenType.COMMA):
            self.advance()
            self.skip_newlines()
            if self.match(TokenType.RBRACKET):
                break
            elements.append(self.parse_expression())
            self.skip_newlines()
        
        self.expect(TokenType.RBRACKET)
        
        return ListLiteral(elements=elements, line=token.line, column=token.column)
    
    def parse_brace_literal(self):
        token = self.advance()
        
        self.skip_newlines()
        
        if self.match(TokenType.RBRACE):
            self.advance()
            return DictLiteral(pairs=[], line=token.line, column=token.column)
        
        first_expr = self.parse_expression()
        self.skip_newlines()
        
        if self.match(TokenType.COLON):
            self.advance()
            first_value = self.parse_expression()
            self.skip_newlines()
            
            if self.match(TokenType.FOR):
                self.advance()
                var_token = self.expect(TokenType.IDENTIFIER)
                self.expect(TokenType.IN)
                iterable = self.parse_or_expression()
                
                condition = None
                if self.match(TokenType.IF):
                    self.advance()
                    condition = self.parse_or_expression()
                
                self.skip_newlines()
                self.expect(TokenType.RBRACE)
                
                return DictComprehension(
                    key_expr=first_expr,
                    value_expr=first_value,
                    variable=var_token.value,
                    iterable=iterable,
                    condition=condition,
                    line=token.line,
                    column=token.column
                )
            
            pairs = [(first_expr, first_value)]
            
            while self.match(TokenType.COMMA):
                self.advance()
                self.skip_newlines()
                if self.match(TokenType.RBRACE):
                    break
                key = self.parse_expression()
                self.expect(TokenType.COLON)
                value = self.parse_expression()
                pairs.append((key, value))
                self.skip_newlines()
            
            self.expect(TokenType.RBRACE)
            return DictLiteral(pairs=pairs, line=token.line, column=token.column)
        
        if self.match(TokenType.FOR):
            self.advance()
            var_token = self.expect(TokenType.IDENTIFIER)
            self.expect(TokenType.IN)
            iterable = self.parse_or_expression()
            
            condition = None
            if self.match(TokenType.IF):
                self.advance()
                condition = self.parse_or_expression()
            
            self.skip_newlines()
            self.expect(TokenType.RBRACE)
            
            return SetComprehension(
                expression=first_expr,
                variable=var_token.value,
                iterable=iterable,
                condition=condition,
                line=token.line,
                column=token.column
            )
        
        elements = [first_expr]
        
        while self.match(TokenType.COMMA):
            self.advance()
            self.skip_newlines()
            if self.match(TokenType.RBRACE):
                break
            elements.append(self.parse_expression())
            self.skip_newlines()
        
        self.expect(TokenType.RBRACE)
        return SetLiteral(elements=elements, line=token.line, column=token.column)
