"""
Code Generator for PyLite language - transforms AST to Python code
"""
from typing import List, Optional, Union
from .ast_nodes import *


class CodeGeneratorError(Exception):
    def __init__(self, message: str, node: ASTNode):
        self.message = message
        self.node = node
        super().__init__(f"Code Generation Error at line {node.line}, column {node.column}: {message}")


class CodeGenerator:
    def __init__(self):
        self.indent_level = 0
        self.indent_str = "    "
    
    def indent(self) -> str:
        return self.indent_str * self.indent_level
    
    def generate(self, node: ASTNode) -> str:
        method_name = f"gen_{type(node).__name__}"
        generator = getattr(self, method_name, None)
        
        if generator is None:
            raise CodeGeneratorError(f"No generator for node type: {type(node).__name__}", node)
        
        return generator(node)
    
    def gen_Program(self, node: Program) -> str:
        lines = []
        for stmt in node.statements:
            code = self.generate(stmt)
            if code:
                lines.append(code)
        return "\n".join(lines)
    
    def gen_NumberLiteral(self, node: NumberLiteral) -> str:
        return str(node.value)
    
    def gen_StringLiteral(self, node: StringLiteral) -> str:
        escaped = node.value.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n').replace('\t', '\\t')
        return f'"{escaped}"'
    
    def gen_FStringLiteral(self, node: FStringLiteral) -> str:
        result = 'f"'
        for part in node.parts:
            if part[0] == 'text':
                escaped = part[1].replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n').replace('\t', '\\t')
                result += escaped
            else:
                result += '{' + part[1] + '}'
        result += '"'
        return result
    
    def gen_BooleanLiteral(self, node: BooleanLiteral) -> str:
        return "True" if node.value else "False"
    
    def gen_NoneLiteral(self, node: NoneLiteral) -> str:
        return "None"
    
    def gen_Identifier(self, node: Identifier) -> str:
        return node.name
    
    def gen_BinaryOp(self, node: BinaryOp) -> str:
        left = self.generate(node.left)
        right = self.generate(node.right)
        return f"({left} {node.operator} {right})"
    
    def gen_UnaryOp(self, node: UnaryOp) -> str:
        operand = self.generate(node.operand)
        if node.operator == "not":
            return f"(not {operand})"
        return f"({node.operator}{operand})"
    
    def gen_ListLiteral(self, node: ListLiteral) -> str:
        elements = [self.generate(elem) for elem in node.elements]
        return f"[{', '.join(elements)}]"
    
    def gen_SetLiteral(self, node: SetLiteral) -> str:
        if not node.elements:
            return "set()"
        elements = [self.generate(elem) for elem in node.elements]
        return "{" + ", ".join(elements) + "}"
    
    def gen_DictLiteral(self, node: DictLiteral) -> str:
        pairs = [f"{self.generate(k)}: {self.generate(v)}" for k, v in node.pairs]
        return "{" + ", ".join(pairs) + "}"
    
    def gen_IndexAccess(self, node: IndexAccess) -> str:
        obj = self.generate(node.object)
        index = self.generate(node.index)
        return f"{obj}[{index}]"
    
    def gen_SliceAccess(self, node: SliceAccess) -> str:
        obj = self.generate(node.object)
        start = self.generate(node.start) if node.start else ""
        end = self.generate(node.end) if node.end else ""
        
        if node.step:
            step = self.generate(node.step)
            return f"{obj}[{start}:{end}:{step}]"
        return f"{obj}[{start}:{end}]"
    
    def gen_MemberAccess(self, node: MemberAccess) -> str:
        obj = self.generate(node.object)
        return f"{obj}.{node.member}"
    
    def gen_FunctionCall(self, node: FunctionCall) -> str:
        callee = self.generate(node.callee)
        args = [self.generate(arg) for arg in node.arguments]
        
        if node.keyword_args:
            for name, value in node.keyword_args:
                args.append(f"{name}={self.generate(value)}")
        
        return f"{callee}({', '.join(args)})"
    
    def gen_AwaitExpression(self, node: AwaitExpression) -> str:
        expr = self.generate(node.expression)
        return f"await {expr}"
    
    def gen_WalrusExpression(self, node: WalrusExpression) -> str:
        value = self.generate(node.value)
        return f"({node.name} := {value})"
    
    def gen_VariableDeclaration(self, node: VariableDeclaration) -> str:
        if node.value is not None:
            value = self.generate(node.value)
            return f"{self.indent()}{node.name} = {value}"
        return f"{self.indent()}{node.name} = None"
    
    def gen_Assignment(self, node: Assignment) -> str:
        target = self.generate(node.target)
        value = self.generate(node.value)
        
        if node.operator == "=":
            return f"{self.indent()}{target} = {value}"
        
        op_map = {
            "+=": "+=",
            "-=": "-=",
            "*=": "*=",
            "/=": "/="
        }
        
        op = op_map.get(node.operator, "=")
        return f"{self.indent()}{target} {op} {value}"
    
    def gen_Parameter(self, param: Union[str, Parameter]) -> str:
        if isinstance(param, str):
            return param
        
        prefix = ""
        if param.is_kwargs:
            prefix = "**"
        elif param.is_args:
            prefix = "*"
        
        if param.default_value is not None:
            default = self.generate(param.default_value)
            return f"{prefix}{param.name}={default}"
        return f"{prefix}{param.name}"
    
    def gen_FunctionDeclaration(self, node: FunctionDeclaration) -> str:
        lines = []
        
        for decorator in node.decorators:
            dec = self.generate(decorator)
            lines.append(f"{self.indent()}@{dec}")
        
        params = []
        for p in node.parameters:
            params.append(self.gen_Parameter(p))
        
        func_name = "__init__" if node.name == "init" else node.name
        
        async_prefix = "async " if node.is_async else ""
        lines.append(f"{self.indent()}{async_prefix}def {func_name}({', '.join(params)}):")
        
        self.indent_level += 1
        
        if not node.body:
            lines.append(f"{self.indent()}pass")
        else:
            for stmt in node.body:
                code = self.generate(stmt)
                if code:
                    lines.append(code)
        
        self.indent_level -= 1
        
        return "\n".join(lines)
    
    def gen_ReturnStatement(self, node: ReturnStatement) -> str:
        if node.value is not None:
            value = self.generate(node.value)
            return f"{self.indent()}return {value}"
        return f"{self.indent()}return"
    
    def gen_IfStatement(self, node: IfStatement) -> str:
        lines = []
        
        condition = self.generate(node.condition)
        lines.append(f"{self.indent()}if {condition}:")
        
        self.indent_level += 1
        if not node.then_body:
            lines.append(f"{self.indent()}pass")
        else:
            for stmt in node.then_body:
                code = self.generate(stmt)
                if code:
                    lines.append(code)
        self.indent_level -= 1
        
        for elif_cond, elif_body in node.elif_clauses:
            elif_condition = self.generate(elif_cond)
            lines.append(f"{self.indent()}elif {elif_condition}:")
            
            self.indent_level += 1
            if not elif_body:
                lines.append(f"{self.indent()}pass")
            else:
                for stmt in elif_body:
                    code = self.generate(stmt)
                    if code:
                        lines.append(code)
            self.indent_level -= 1
        
        if node.else_body:
            lines.append(f"{self.indent()}else:")
            self.indent_level += 1
            for stmt in node.else_body:
                code = self.generate(stmt)
                if code:
                    lines.append(code)
            self.indent_level -= 1
        
        return "\n".join(lines)
    
    def gen_WhileStatement(self, node: WhileStatement) -> str:
        lines = []
        
        condition = self.generate(node.condition)
        lines.append(f"{self.indent()}while {condition}:")
        
        self.indent_level += 1
        if not node.body:
            lines.append(f"{self.indent()}pass")
        else:
            for stmt in node.body:
                code = self.generate(stmt)
                if code:
                    lines.append(code)
        self.indent_level -= 1
        
        return "\n".join(lines)
    
    def gen_ForStatement(self, node: ForStatement) -> str:
        lines = []
        
        iterable = self.generate(node.iterable)
        lines.append(f"{self.indent()}for {node.variable} in {iterable}:")
        
        self.indent_level += 1
        if not node.body:
            lines.append(f"{self.indent()}pass")
        else:
            for stmt in node.body:
                code = self.generate(stmt)
                if code:
                    lines.append(code)
        self.indent_level -= 1
        
        return "\n".join(lines)
    
    def gen_BreakStatement(self, node: BreakStatement) -> str:
        return f"{self.indent()}break"
    
    def gen_ContinueStatement(self, node: ContinueStatement) -> str:
        return f"{self.indent()}continue"
    
    def gen_PrintStatement(self, node: PrintStatement) -> str:
        args = [self.generate(arg) for arg in node.arguments]
        return f"{self.indent()}print({', '.join(args)})"
    
    def gen_ExpressionStatement(self, node: ExpressionStatement) -> str:
        expr = self.generate(node.expression)
        return f"{self.indent()}{expr}"
    
    def gen_ClassDeclaration(self, node: ClassDeclaration) -> str:
        lines = []
        
        for decorator in node.decorators:
            dec = self.generate(decorator)
            lines.append(f"{self.indent()}@{dec}")
        
        if node.parent:
            lines.append(f"{self.indent()}class {node.name}({node.parent}):")
        else:
            lines.append(f"{self.indent()}class {node.name}:")
        
        self.indent_level += 1
        
        if not node.body:
            lines.append(f"{self.indent()}pass")
        else:
            for stmt in node.body:
                code = self.generate(stmt)
                if code:
                    lines.append(code)
        
        self.indent_level -= 1
        
        return "\n".join(lines)
    
    def gen_ImportStatement(self, node: ImportStatement) -> str:
        if node.from_import:
            names = ", ".join(node.names)
            return f"{self.indent()}from {node.module} import {names}"
        else:
            if node.alias:
                return f"{self.indent()}import {node.module} as {node.alias}"
            return f"{self.indent()}import {node.module}"
    
    def gen_TryStatement(self, node: TryStatement) -> str:
        lines = []
        
        lines.append(f"{self.indent()}try:")
        
        self.indent_level += 1
        if not node.try_body:
            lines.append(f"{self.indent()}pass")
        else:
            for stmt in node.try_body:
                code = self.generate(stmt)
                if code:
                    lines.append(code)
        self.indent_level -= 1
        
        if node.except_handlers:
            for handler in node.except_handlers:
                if handler.except_type and handler.except_var:
                    lines.append(f"{self.indent()}except {handler.except_type} as {handler.except_var}:")
                elif handler.except_type:
                    lines.append(f"{self.indent()}except {handler.except_type}:")
                else:
                    lines.append(f"{self.indent()}except:")
                
                self.indent_level += 1
                if not handler.body:
                    lines.append(f"{self.indent()}pass")
                else:
                    for stmt in handler.body:
                        code = self.generate(stmt)
                        if code:
                            lines.append(code)
                self.indent_level -= 1
        elif node.except_body:
            if node.except_type and node.except_var:
                lines.append(f"{self.indent()}except {node.except_type} as {node.except_var}:")
            elif node.except_type:
                lines.append(f"{self.indent()}except {node.except_type}:")
            else:
                lines.append(f"{self.indent()}except:")
            
            self.indent_level += 1
            for stmt in node.except_body:
                code = self.generate(stmt)
                if code:
                    lines.append(code)
            self.indent_level -= 1
        
        if node.finally_body:
            lines.append(f"{self.indent()}finally:")
            self.indent_level += 1
            for stmt in node.finally_body:
                code = self.generate(stmt)
                if code:
                    lines.append(code)
            self.indent_level -= 1
        
        return "\n".join(lines)
    
    def gen_RaiseStatement(self, node: RaiseStatement) -> str:
        if node.exception is not None:
            exception = self.generate(node.exception)
            return f"{self.indent()}raise {exception}"
        return f"{self.indent()}raise"
    
    def gen_LambdaExpression(self, node: LambdaExpression) -> str:
        params = []
        for p in node.parameters:
            params.append(self.gen_Parameter(p))
        body = self.generate(node.body)
        return f"lambda {', '.join(params)}: {body}"
    
    def gen_ListComprehension(self, node: ListComprehension) -> str:
        expr = self.generate(node.expression)
        iterable = self.generate(node.iterable)
        
        if node.condition is not None:
            condition = self.generate(node.condition)
            return f"[{expr} for {node.variable} in {iterable} if {condition}]"
        return f"[{expr} for {node.variable} in {iterable}]"
    
    def gen_DictComprehension(self, node: DictComprehension) -> str:
        key = self.generate(node.key_expr)
        value = self.generate(node.value_expr)
        iterable = self.generate(node.iterable)
        
        if node.condition is not None:
            condition = self.generate(node.condition)
            return "{" + f"{key}: {value} for {node.variable} in {iterable} if {condition}" + "}"
        return "{" + f"{key}: {value} for {node.variable} in {iterable}" + "}"
    
    def gen_SetComprehension(self, node: SetComprehension) -> str:
        expr = self.generate(node.expression)
        iterable = self.generate(node.iterable)
        
        if node.condition is not None:
            condition = self.generate(node.condition)
            return "{" + f"{expr} for {node.variable} in {iterable} if {condition}" + "}"
        return "{" + f"{expr} for {node.variable} in {iterable}" + "}"
    
    def gen_TernaryExpression(self, node: TernaryExpression) -> str:
        condition = self.generate(node.condition)
        true_value = self.generate(node.true_value)
        false_value = self.generate(node.false_value)
        return f"({true_value} if {condition} else {false_value})"
    
    def gen_MatchStatement(self, node: MatchStatement) -> str:
        lines = []
        
        subject = self.generate(node.subject)
        lines.append(f"{self.indent()}match {subject}:")
        
        self.indent_level += 1
        
        for case in node.cases:
            if case.is_default:
                lines.append(f"{self.indent()}case _:")
            else:
                pattern = self.generate(case.pattern)
                if case.guard:
                    guard = self.generate(case.guard)
                    lines.append(f"{self.indent()}case {pattern} if {guard}:")
                else:
                    lines.append(f"{self.indent()}case {pattern}:")
            
            self.indent_level += 1
            if not case.body:
                lines.append(f"{self.indent()}pass")
            else:
                for stmt in case.body:
                    code = self.generate(stmt)
                    if code:
                        lines.append(code)
            self.indent_level -= 1
        
        self.indent_level -= 1
        
        return "\n".join(lines)
    
    def gen_WithStatement(self, node: WithStatement) -> str:
        lines = []
        
        items_str = []
        for item in node.items:
            ctx = self.generate(item.context)
            if item.alias:
                items_str.append(f"{ctx} as {item.alias}")
            else:
                items_str.append(ctx)
        
        async_prefix = "async " if node.is_async else ""
        lines.append(f"{self.indent()}{async_prefix}with {', '.join(items_str)}:")
        
        self.indent_level += 1
        if not node.body:
            lines.append(f"{self.indent()}pass")
        else:
            for stmt in node.body:
                code = self.generate(stmt)
                if code:
                    lines.append(code)
        self.indent_level -= 1
        
        return "\n".join(lines)
    
    def gen_PassStatement(self, node: PassStatement) -> str:
        return f"{self.indent()}pass"
