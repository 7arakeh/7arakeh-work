"""MARS-free output-equivalence checks for --opt cf on every group test case."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TESTS = ROOT / "tests"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
    sys.path.insert(0, str(TESTS))

from compiler import compile_source  # noqa: E402
from mips_sim import SimError, run_asm  # noqa: E402


class TestSimulator(unittest.TestCase):
    def test_runs_data_loop_and_print(self):
        asm = """
.data
n: .word 0
.text
main:
li $t0, 3
sw $t0, n
loop:
lw $t1, n
beq $t1, $zero, done
li $v0, 1
move $a0, $t1
syscall
li $a0, 10
li $v0, 11
syscall
addi $t1, $t1, -1
sw $t1, n
j loop
done:
li $v0, 10
syscall
"""
        self.assertEqual(run_asm(asm), "3\n2\n1")

    def test_detects_infinite_loop(self):
        asm = "main:\nj main\n"
        with self.assertRaises(SimError):
            run_asm(asm, max_steps=50)


class TestConstantFoldingEquivalence(unittest.TestCase):
    def test_cf_printed_output_matches_baseline_on_all_samples(self):
        samples = sorted(TESTS.glob("sample*.txt"), key=lambda p: int("".join(c for c in p.stem if c.isdigit()) or 0))
        self.assertEqual(len(samples), 10)
        for sample in samples:
            with self.subTest(sample=sample.name):
                source = sample.read_text(encoding="utf-8")
                base_asm, _ = compile_source(source, "none")
                cf_asm, _ = compile_source(source, "cf")
                base_out = run_asm("\n".join(base_asm))
                cf_out = run_asm("\n".join(cf_asm))
                self.assertEqual(base_out, cf_out)
                expected = sample.with_suffix(".out")
                if expected.exists():
                    self.assertEqual(base_out, expected.read_text(encoding="utf-8").strip())


if __name__ == "__main__":
    unittest.main()
