"""
AST Node definitions for PyLite language
"""
from dataclasses import dataclass, field
from typing import List, Optional, Any, Union


@dataclass
class ASTNode:
    line: int = 0
    column: int = 0


@dataclass
class Program(ASTNode):
    statements: List['Statement'] = field(default_factory=list)


@dataclass
class Statement(ASTNode):
    pass


@dataclass
class Expression(ASTNode):
    pass


@dataclass
class NumberLiteral(Expression):
    value: Union[int, float] = 0


@dataclass
class StringLiteral(Expression):
    value: str = ""


@dataclass
class FStringLiteral(Expression):
    parts: List[Union[str, 'Expression']] = field(default_factory=list)


@dataclass
class BooleanLiteral(Expression):
    value: bool = False


@dataclass
class NoneLiteral(Expression):
    pass


@dataclass
class Identifier(Expression):
    name: str = ""


@dataclass
class BinaryOp(Expression):
    left: Optional['Expression'] = None
    operator: str = ""
    right: Optional['Expression'] = None


@dataclass
class UnaryOp(Expression):
    operator: str = ""
    operand: Optional['Expression'] = None


@dataclass
class ListLiteral(Expression):
    elements: List[Expression] = field(default_factory=list)


@dataclass
class SetLiteral(Expression):
    elements: List[Expression] = field(default_factory=list)


@dataclass
class DictLiteral(Expression):
    pairs: List[tuple] = field(default_factory=list)


@dataclass
class IndexAccess(Expression):
    object: Optional['Expression'] = None
    index: Optional['Expression'] = None


@dataclass
class SliceAccess(Expression):
    object: Optional['Expression'] = None
    start: Optional['Expression'] = None
    end: Optional['Expression'] = None
    step: Optional['Expression'] = None


@dataclass
class MemberAccess(Expression):
    object: Optional['Expression'] = None
    member: str = ""


@dataclass
class FunctionCall(Expression):
    callee: Optional['Expression'] = None
    arguments: List['Expression'] = field(default_factory=list)
    keyword_args: List[tuple] = field(default_factory=list)


@dataclass
class AwaitExpression(Expression):
    expression: Optional['Expression'] = None


@dataclass
class WalrusExpression(Expression):
    name: str = ""
    value: Optional['Expression'] = None


@dataclass
class VariableDeclaration(Statement):
    name: str = ""
    value: Optional[Expression] = None
    is_const: bool = False


@dataclass
class Assignment(Statement):
    target: Optional['Expression'] = None
    operator: str = "="
    value: Optional['Expression'] = None


@dataclass
class Parameter:
    name: str = ""
    default_value: Optional['Expression'] = None
    is_args: bool = False
    is_kwargs: bool = False


@dataclass
class FunctionDeclaration(Statement):
    name: str = ""
    parameters: List[Union[str, Parameter]] = field(default_factory=list)
    body: List[Statement] = field(default_factory=list)
    return_type: Optional[str] = None
    decorators: List['Expression'] = field(default_factory=list)
    is_async: bool = False


@dataclass
class ReturnStatement(Statement):
    value: Optional[Expression] = None


@dataclass
class IfStatement(Statement):
    condition: Optional['Expression'] = None
    then_body: List['Statement'] = field(default_factory=list)
    elif_clauses: List[tuple] = field(default_factory=list)
    else_body: List['Statement'] = field(default_factory=list)


@dataclass
class WhileStatement(Statement):
    condition: Optional['Expression'] = None
    body: List['Statement'] = field(default_factory=list)


@dataclass
class ForStatement(Statement):
    variable: str = ""
    iterable: Optional['Expression'] = None
    body: List['Statement'] = field(default_factory=list)


@dataclass
class BreakStatement(Statement):
    pass


@dataclass
class ContinueStatement(Statement):
    pass


@dataclass
class PrintStatement(Statement):
    arguments: List[Expression] = field(default_factory=list)


@dataclass
class ExpressionStatement(Statement):
    expression: Optional['Expression'] = None


@dataclass
class ClassDeclaration(Statement):
    name: str = ""
    parent: Optional[str] = None
    body: List[Statement] = field(default_factory=list)
    decorators: List['Expression'] = field(default_factory=list)


@dataclass
class ImportStatement(Statement):
    module: str = ""
    names: List[str] = field(default_factory=list)
    alias: Optional[str] = None
    from_import: bool = False


@dataclass
class ExceptHandler:
    except_type: Optional[str] = None
    except_var: Optional[str] = None
    body: List['Statement'] = field(default_factory=list)


@dataclass
class TryStatement(Statement):
    try_body: List['Statement'] = field(default_factory=list)
    except_handlers: List[ExceptHandler] = field(default_factory=list)
    except_body: List['Statement'] = field(default_factory=list)
    except_var: Optional[str] = None
    except_type: Optional[str] = None
    finally_body: List['Statement'] = field(default_factory=list)


@dataclass
class RaiseStatement(Statement):
    exception: Optional['Expression'] = None


@dataclass
class LambdaExpression(Expression):
    parameters: List[Union[str, Parameter]] = field(default_factory=list)
    body: Optional['Expression'] = None


@dataclass
class ListComprehension(Expression):
    expression: Optional['Expression'] = None
    variable: str = ""
    iterable: Optional['Expression'] = None
    condition: Optional['Expression'] = None


@dataclass
class DictComprehension(Expression):
    key_expr: Optional['Expression'] = None
    value_expr: Optional['Expression'] = None
    variable: str = ""
    iterable: Optional['Expression'] = None
    condition: Optional['Expression'] = None


@dataclass
class SetComprehension(Expression):
    expression: Optional['Expression'] = None
    variable: str = ""
    iterable: Optional['Expression'] = None
    condition: Optional['Expression'] = None


@dataclass
class TypedVariable(Statement):
    name: str = ""
    type_annotation: str = ""
    value: Optional['Expression'] = None
    is_const: bool = False


@dataclass
class TypedParameter:
    name: str = ""
    type_annotation: Optional[str] = None
    default_value: Optional['Expression'] = None


@dataclass
class RangeExpression(Expression):
    start: Optional['Expression'] = None
    end: Optional['Expression'] = None
    step: Optional['Expression'] = None


@dataclass
class SliceExpression(Expression):
    object: Optional['Expression'] = None
    start: Optional['Expression'] = None
    end: Optional['Expression'] = None
    step: Optional['Expression'] = None


@dataclass
class TernaryExpression(Expression):
    condition: Optional['Expression'] = None
    true_value: Optional['Expression'] = None
    false_value: Optional['Expression'] = None


@dataclass
class CaseClause:
    pattern: Optional['Expression'] = None
    guard: Optional['Expression'] = None
    body: List['Statement'] = field(default_factory=list)
    is_default: bool = False


@dataclass
class MatchStatement(Statement):
    subject: Optional['Expression'] = None
    cases: List[CaseClause] = field(default_factory=list)


@dataclass
class WithItem:
    context: Optional['Expression'] = None
    alias: Optional[str] = None


@dataclass
class WithStatement(Statement):
    items: List[WithItem] = field(default_factory=list)
    body: List['Statement'] = field(default_factory=list)
    is_async: bool = False


@dataclass
class AsyncFunctionDeclaration(Statement):
    name: str = ""
    parameters: List[Union[str, Parameter]] = field(default_factory=list)
    body: List[Statement] = field(default_factory=list)
    return_type: Optional[str] = None
    decorators: List['Expression'] = field(default_factory=list)


@dataclass
class PassStatement(Statement):
    pass
