from lexer import Token
from ast_nodes import (
    ASTNode,
    Program,
    FuncDef,
    VarDecl,
    ArrayDecl,
    Assign,
    IfStmt,
    WhileStmt,
    ForStmt,
    PrintStmt,
    ReturnStmt,
    TernaryOp,
    BinaryOp,
    NumberLit,
    Var,
    ArrayAccess,
    FuncCall,
)


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0

    def _current(self) -> Token:
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return self.tokens[-1]

    def _peek(self, offset: int = 1) -> Token:
        idx = self.pos + offset
        if 0 <= idx < len(self.tokens):
            return self.tokens[idx]
        return self.tokens[-1]

    def _check(self, kind: str, offset: int = 0) -> bool:
        return self._peek(offset).kind == kind

    def _advance(self) -> Token:
        tok = self._current()
        if tok.kind != "EOF":
            self.pos += 1
        return tok

    def _expect(self, kind: str, message: str | None = None) -> Token:
        tok = self._current()
        if tok.kind == kind:
            return self._advance()
        msg = message or f"Expected {kind}, got {tok.kind} ('{tok.value}')"
        raise SyntaxError(f"Line {tok.line}: {msg}")

    def parse(self) -> Program:
        functions: list[FuncDef] = []
        statements: list[ASTNode] = []

        while not self._check("EOF"):
            if (
                self._check("INT", 0)
                and self._check("IDENT", 1)
                and self._check("LPAREN", 2)
            ):
                functions.append(self._parse_func_def())
            else:
                statements.append(self._parse_statement())

        return Program(line=1, functions=functions, statements=statements)

    def _parse_func_def(self) -> FuncDef:
        int_tok = self._expect("INT")
        name_tok = self._expect("IDENT", "Expected function name")
        self._expect("LPAREN")
        params: list[str] = []
        if not self._check("RPAREN"):
            params = self._parse_param_list()
        self._expect("RPAREN")
        body = self._parse_block()
        return FuncDef(
            line=int_tok.line,
            name=name_tok.value,
            params=params,
            body=body,
        )

    def _parse_param_list(self) -> list[str]:
        params: list[str] = []
        while True:
            self._expect("INT", "Expected 'int' in parameter list")
            name_tok = self._expect("IDENT", "Expected parameter name")
            params.append(name_tok.value)
            if not self._check("COMMA"):
                break
            self._advance()
        return params

    def _parse_block(self) -> list[ASTNode]:
        self._expect("LBRACE")
        stmts: list[ASTNode] = []
        while not self._check("RBRACE") and not self._check("EOF"):
            stmts.append(self._parse_statement())
        self._expect("RBRACE", "Expected '}' to close block")
        return stmts

    def _parse_statement(self) -> ASTNode:
        tok = self._current()
        if tok.kind == "INT":
            return self._parse_decl()
        if tok.kind == "IF":
            return self._parse_if()
        if tok.kind == "WHILE":
            return self._parse_while()
        if tok.kind == "FOR":
            return self._parse_for()
        if tok.kind == "PRINT":
            return self._parse_print()
        if tok.kind == "RETURN":
            return self._parse_return()
        if tok.kind == "IDENT":
            stmt = self._parse_assignment()
            self._expect("SEMI", "Expected ';'")
            return stmt

        raise SyntaxError(
            f"Line {tok.line}: Unexpected token {tok.kind} ('{tok.value}')"
        )

    def _parse_decl(self) -> ASTNode:
        return self._parse_var_decl(consume_semi=True)

    def _parse_var_decl(self, consume_semi: bool = True) -> ASTNode:
        int_tok = self._expect("INT")
        name_tok = self._expect("IDENT", "Expected variable name")

        if self._check("LBRACKET"):
            self._advance()
            size_tok = self._expect("NUMBER", "Expected array size literal")
            self._expect("RBRACKET")
            if consume_semi:
                self._expect("SEMI", "Expected ';'")
            return ArrayDecl(
                line=int_tok.line,
                name=name_tok.value,
                size=int(size_tok.value),
            )

        init = None
        if self._check("ASSIGN"):
            self._advance()
            init = self._parse_expr()
        if consume_semi:
            self._expect("SEMI", "Expected ';'")
        return VarDecl(line=int_tok.line, name=name_tok.value, init=init)

    def _parse_if(self) -> IfStmt:
        if_tok = self._expect("IF")
        self._expect("LPAREN")
        cond = self._parse_expr()
        self._expect("RPAREN")
        then_body = self._parse_block()
        else_body: list[ASTNode] = []
        if self._check("ELSE"):
            self._advance()
            else_body = self._parse_block()
        return IfStmt(
            line=if_tok.line,
            cond=cond,
            then_body=then_body,
            else_body=else_body,
        )

    def _parse_while(self) -> WhileStmt:
        while_tok = self._expect("WHILE")
        self._expect("LPAREN")
        cond = self._parse_expr()
        self._expect("RPAREN")
        body = self._parse_block()
        return WhileStmt(line=while_tok.line, cond=cond, body=body)

    def _parse_for(self) -> ForStmt:
        for_tok = self._expect("FOR")
        self._expect("LPAREN")

        init = None
        if not self._check("SEMI"):
            if self._check("INT"):
                init = self._parse_var_decl(consume_semi=False)
            else:
                init = self._parse_assignment()
        self._expect("SEMI")

        cond = None
        if not self._check("SEMI"):
            cond = self._parse_expr()
        self._expect("SEMI")

        step = None
        if not self._check("RPAREN"):
            step = self._parse_assignment()
        self._expect("RPAREN")

        body = self._parse_block()
        return ForStmt(
            line=for_tok.line,
            init=init,
            cond=cond,
            step=step,
            body=body,
        )

    def _parse_print(self) -> PrintStmt:
        tok = self._expect("PRINT")
        self._expect("LPAREN")
        expr = self._parse_expr()
        self._expect("RPAREN")
        self._expect("SEMI", "Expected ';'")
        return PrintStmt(line=tok.line, expr=expr)

    def _parse_return(self) -> ReturnStmt:
        tok = self._expect("RETURN")
        expr = self._parse_expr()
        self._expect("SEMI", "Expected ';'")
        return ReturnStmt(line=tok.line, expr=expr)

    def _parse_assignment(self) -> Assign:
        name_tok = self._expect("IDENT", "Expected identifier in assignment")
        target: Var | ArrayAccess
        if self._check("LBRACKET"):
            self._advance()
            index = self._parse_expr()
            self._expect("RBRACKET")
            target = ArrayAccess(
                line=name_tok.line,
                name=name_tok.value,
                index=index,
            )
        else:
            target = Var(line=name_tok.line, name=name_tok.value)

        self._expect("ASSIGN", "Expected '='")
        value = self._parse_expr()
        return Assign(line=name_tok.line, target=target, value=value)

    def _parse_expr(self) -> ASTNode:
        return self._parse_ternary()

    def _parse_ternary(self) -> ASTNode:
        cond = self._parse_comparison()
        if self._check("QUESTION"):
            q_tok = self._advance()
            true_expr = self._parse_expr()
            self._expect("COLON")
            false_expr = self._parse_expr()
            return TernaryOp(
                line=q_tok.line,
                cond=cond,
                true_expr=true_expr,
                false_expr=false_expr,
            )
        return cond

    def _parse_comparison(self) -> ASTNode:
        node = self._parse_add_sub()
        while self._current().kind in ("LT", "GT", "LE", "GE", "EQ", "NE"):
            op_tok = self._advance()
            right = self._parse_add_sub()
            node = BinaryOp(
                line=op_tok.line,
                op=op_tok.value,
                left=node,
                right=right,
            )
        return node

    def _parse_add_sub(self) -> ASTNode:
        node = self._parse_mul()
        while self._current().kind in ("PLUS", "MINUS"):
            op_tok = self._advance()
            right = self._parse_mul()
            node = BinaryOp(
                line=op_tok.line,
                op=op_tok.value,
                left=node,
                right=right,
            )
        return node

    def _parse_mul(self) -> ASTNode:
        node = self._parse_primary()
        while self._check("STAR") or self._check("LSHIFT"):
            op_tok = self._advance()
            right = self._parse_primary()
            node = BinaryOp(
                line=op_tok.line,
                op=op_tok.value,
                left=node,
                right=right,
            )
        return node

    def _parse_primary(self) -> ASTNode:
        tok = self._current()

        if tok.kind == "NUMBER":
            self._advance()
            return NumberLit(line=tok.line, value=int(tok.value))

        if tok.kind == "IDENT":
            self._advance()
            if self._check("LBRACKET"):
                self._advance()
                index = self._parse_expr()
                self._expect("RBRACKET")
                return ArrayAccess(line=tok.line, name=tok.value, index=index)
            if self._check("LPAREN"):
                self._advance()
                args: list[ASTNode] = []
                if not self._check("RPAREN"):
                    args.append(self._parse_expr())
                    while self._check("COMMA"):
                        self._advance()
                        args.append(self._parse_expr())
                self._expect("RPAREN")
                return FuncCall(line=tok.line, name=tok.value, args=args)
            return Var(line=tok.line, name=tok.value)

        if tok.kind == "LPAREN":
            self._advance()
            expr = self._parse_expr()
            self._expect("RPAREN")
            return expr

        if tok.kind == "MINUS":
            self._advance()
            operand = self._parse_primary()
            return BinaryOp(
                line=tok.line,
                op="-",
                left=NumberLit(line=tok.line, value=0),
                right=operand,
            )

        raise SyntaxError(
            f"Line {tok.line}: Expected expression, got {tok.kind} ('{tok.value}')"
        )
