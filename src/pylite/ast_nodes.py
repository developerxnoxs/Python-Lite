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
class DictLiteral(Expression):
    pairs: List[tuple] = field(default_factory=list)


@dataclass
class IndexAccess(Expression):
    object: Optional['Expression'] = None
    index: Optional['Expression'] = None


@dataclass
class MemberAccess(Expression):
    object: Optional['Expression'] = None
    member: str = ""


@dataclass
class FunctionCall(Expression):
    callee: Optional['Expression'] = None
    arguments: List['Expression'] = field(default_factory=list)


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
class FunctionDeclaration(Statement):
    name: str = ""
    parameters: List[str] = field(default_factory=list)
    body: List[Statement] = field(default_factory=list)
    return_type: Optional[str] = None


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


@dataclass
class ImportStatement(Statement):
    module: str = ""
    names: List[str] = field(default_factory=list)
    alias: Optional[str] = None
    from_import: bool = False
