"""Unit tests for the Constant Folding pass (optimizations/cf.py)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from ast_nodes import (  # noqa: E402
    ArrayAccess,
    Assign,
    BinaryOp,
    ForStmt,
    FuncCall,
    FuncDef,
    IfStmt,
    NumberLit,
    PrintStmt,
    Program,
    ReturnStmt,
    TernaryOp,
    Var,
    VarDecl,
    WhileStmt,
)
from optimizations.cf import optimize_ast  # noqa: E402


def num(value: int, line: int = 1) -> NumberLit:
    return NumberLit(line=line, value=value)


def binop(op: str, left, right, line: int = 1) -> BinaryOp:
    return BinaryOp(line=line, op=op, left=left, right=right)


class TestConstantFolding(unittest.TestCase):
    def test_spec_example_4_times_5_plus_2(self):
        program = Program(line=1, functions=[], statements=[PrintStmt(line=1, expr=binop("+", binop("*", num(4), num(5)), num(2)))])
        folded, metrics = optimize_ast(program)
        self.assertEqual(folded.statements[0].expr, num(22))
        self.assertEqual(metrics, {"expressions_folded": 2, "literals_absorbed": 4})

    def test_all_comparison_operators(self):
        cases = [
            ("<", 3, 4, 1),
            (">", 3, 4, 0),
            ("<=", 4, 4, 1),
            (">=", 3, 4, 0),
            ("==", 4, 4, 1),
            ("!=", 4, 4, 0),
        ]
        for op, left, right, expected in cases:
            with self.subTest(op=op):
                program = Program(line=1, functions=[], statements=[PrintStmt(line=1, expr=binop(op, num(left), num(right)))])
                folded, metrics = optimize_ast(program)
                self.assertEqual(folded.statements[0].expr, num(expected))
                self.assertEqual(metrics["expressions_folded"], 1)

    def test_constant_ternary_folds_to_chosen_branch(self):
        for cond, expected in [(1, 7), (0, 9)]:
            with self.subTest(cond=cond):
                program = Program(
                    line=1,
                    functions=[],
                    statements=[PrintStmt(line=1, expr=TernaryOp(line=1, cond=num(cond), true_expr=num(7), false_expr=num(9)))],
                )
                folded, metrics = optimize_ast(program)
                self.assertEqual(folded.statements[0].expr, num(expected))
                self.assertEqual(metrics, {"expressions_folded": 1, "literals_absorbed": 1})

    def test_folds_in_every_ast_context(self):
        program = Program(
            line=1,
            functions=[
                FuncDef(
                    line=1,
                    name="f",
                    params=["p"],
                    body=[ReturnStmt(line=1, expr=binop("-", num(8), num(3)))],
                )
            ],
            statements=[
                VarDecl(line=1, name="x", init=binop("+", num(2), num(3))),
                Assign(line=1, target=ArrayAccess(line=1, name="a", index=binop("+", num(1), num(1))), value=num(10)),
                IfStmt(line=1, cond=binop("==", num(1), num(1)), then_body=[PrintStmt(line=1, expr=num(42))], else_body=[]),
                WhileStmt(line=1, cond=binop("<", num(1), num(0)), body=[]),
                ForStmt(
                    line=1,
                    init=Assign(line=1, target=Var(line=1, name="i"), value=binop("*", num(2), num(2))),
                    cond=binop("<", Var(line=1, name="i"), num(5)),
                    step=Assign(line=1, target=Var(line=1, name="i"), value=binop("+", Var(line=1, name="i"), num(1))),
                    body=[PrintStmt(line=1, expr=FuncCall(line=1, name="f", args=[binop("+", num(6), num(6))]))],
                ),
                PrintStmt(line=1, expr=binop("+", Var(line=1, name="x"), Var(line=1, name="x"))),
            ],
        )
        folded, metrics = optimize_ast(program)
        self.assertEqual(folded.functions[0].body[0].expr, num(5))
        self.assertEqual(folded.statements[0].init, num(5))
        self.assertEqual(folded.statements[1].target.index, num(2))
        self.assertEqual(folded.statements[2].cond, num(1))
        self.assertEqual(folded.statements[3].cond, num(0))
        self.assertEqual(folded.statements[4].init.value, num(4))
        self.assertIsInstance(folded.statements[4].cond, BinaryOp)  # variable condition must not fold
        self.assertIsInstance(folded.statements[4].step.value, BinaryOp)
        self.assertEqual(folded.statements[4].body[0].expr.args[0], num(12))
        self.assertIsInstance(folded.statements[5].expr, BinaryOp)
        self.assertEqual(metrics, {"expressions_folded": 7, "literals_absorbed": 14})

    def test_overflow_stays_unfolded_for_mips32_safety(self):
        expressions = [
            binop("+", num(2147483647), num(1)),
            binop("-", num(-2147483648), num(1)),
            binop("*", num(100000), num(100000)),
            binop("<<", num(1), num(31)),
        ]
        program = Program(line=1, functions=[], statements=[PrintStmt(line=1, expr=expr) for expr in expressions])
        folded, metrics = optimize_ast(program)
        for stmt in folded.statements:
            self.assertIsInstance(stmt.expr, BinaryOp)
        self.assertEqual(metrics, {"expressions_folded": 0, "literals_absorbed": 0})

    def test_bounded_32_bit_expression_folds(self):
        program = Program(line=1, functions=[], statements=[PrintStmt(line=1, expr=binop("+", num(2147483647), num(0)))])
        folded, metrics = optimize_ast(program)
        self.assertEqual(folded.statements[0].expr, num(2147483647))
        self.assertEqual(metrics, {"expressions_folded": 1, "literals_absorbed": 2})

    def test_constant_shift_folds(self):
        program = Program(line=1, functions=[], statements=[PrintStmt(line=1, expr=binop("<<", num(3), num(4)))])
        folded, metrics = optimize_ast(program)
        self.assertEqual(folded.statements[0].expr, num(48))
        self.assertEqual(metrics, {"expressions_folded": 1, "literals_absorbed": 2})

    def test_variable_expressions_do_not_fold(self):
        program = Program(line=1, functions=[], statements=[PrintStmt(line=1, expr=binop("+", Var(line=1, name="x"), num(5)))])
        folded, metrics = optimize_ast(program)
        self.assertIsInstance(folded.statements[0].expr, BinaryOp)
        self.assertEqual(metrics, {"expressions_folded": 0, "literals_absorbed": 0})

    def test_input_ast_is_not_mutated(self):
        original = Program(line=1, functions=[], statements=[PrintStmt(line=1, expr=binop("*", num(4), num(5)))])
        folded, _ = optimize_ast(original)
        self.assertIsInstance(original.statements[0].expr, BinaryOp)
        self.assertEqual(folded.statements[0].expr, num(20))


if __name__ == "__main__":
    unittest.main()
