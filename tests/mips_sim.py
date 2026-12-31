"""Minimal MIPS32 subset interpreter for MARS-free output-equivalence checks.

Supports the instruction forms emitted by codegen.py (and the peephole pass):
data labels (.word/.space), arithmetic/logical/shift/immediate forms, loads and
stores (label and base+offset), branches/jumps/calls, and syscalls 1/11/10.

This is a verification aid, not a replacement for MARS: 32-bit signed values wrap
on arithmetic (MARS 'add'/'sub' trap on signed overflow, which valid compiler
inputs avoid) and the MARS I/O syscall surface is limited to what this compiler
emits. Use Mars4_5.jar with tests/mars_harness.py for the final check.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

DATA_BASE = 0x10010000
STACK_TOP = 0x7FFFEFFC
STEP_LIMIT = 200_000

REG_NAMES = {
    "$zero": 0, "$at": 1,
    "$v0": 2, "$v1": 3,
    "$a0": 4, "$a1": 5, "$a2": 6, "$a3": 7,
    "$t0": 8, "$t1": 9, "$t2": 10, "$t3": 11,
    "$t4": 12, "$t5": 13, "$t6": 14, "$t7": 15,
    "$s0": 16, "$s1": 17, "$s2": 18, "$s3": 19,
    "$s4": 20, "$s5": 21, "$s6": 22, "$s7": 23,
    "$t8": 24, "$t9": 25,
    "$sp": 29, "$fp": 30, "$ra": 31,
}


def i32(value: int) -> int:
    return ((value + (1 << 31)) % (1 << 32)) - (1 << 31)


def u32(value: int) -> int:
    return value % (1 << 32)


class SimError(RuntimeError):
    pass


def _reg(token: str) -> int:
    token = token.strip()
    if token not in REG_NAMES:
        raise SimError(f"unknown register {token!r}")
    return REG_NAMES[token]


def _operand(token: str) -> int:
    token = token.strip()
    if token.startswith("$"):
        return _reg(token)
    return int(token, 0)


def _mem_operand(token: str, registers: list[int], labels: dict[str, int]) -> int:
    m = re.fullmatch(r"(-?\d+)\(\$(\w+)\)", token.strip())
    if m:
        return i32(registers[REG_NAMES["$" + m.group(2)]] + int(m.group(1)))
    if token.strip() in labels:
        return labels[token.strip()]
    raise SimError(f"unsupported memory operand {token!r}")


def run_asm(asm: str | list[str], max_steps: int = STEP_LIMIT) -> str:
    """Execute MIPS assembly text and return printed output (lines joined by '\\n')."""
    lines = asm.splitlines() if isinstance(asm, str) else list(asm)
    labels: dict[str, int] = {}
    text: list[str] = []
    data_cursor = DATA_BASE
    in_data = False

    for raw in lines:
        line = raw.split("#")[0].strip()
        if not line:
            continue
        if line == ".data":
            in_data = True
            continue
        if line == ".text":
            in_data = False
            continue
        if line.startswith("."):
            continue
        if in_data:
            if ":" in line:
                name, rest = line.split(":", 1)
                labels[name.strip()] = data_cursor
                line = rest.strip()
                if not line:
                    continue
            if line.startswith(".word"):
                data_cursor += 4 * len(line.split(None, 1)[1].split(","))
            elif line.startswith(".space"):
                data_cursor += int(line.split()[1])
            else:
                raise SimError(f"unsupported data directive {line!r}")
        elif line.endswith(":"):
            labels[line[:-1].strip()] = len(text)
        else:
            text.append(line)

    registers = [0] * 32
    registers[REG_NAMES["$sp"]] = STACK_TOP
    memory: dict[int, int] = {}
    output: list[str] = []
    buffer = ""
    pc = labels.get("main", 0)

    for _ in range(max_steps):
        if pc < 0 or pc >= len(text):
            raise SimError(f"PC out of range: {pc}")
        line = text[pc]
        pc += 1
        parts = line.replace(",", " ").split()
        op = parts[0].lower()
        args = parts[1:]

        if op == "syscall":
            syscall = registers[REG_NAMES["$v0"]]
            if syscall == 1:
                buffer += str(registers[REG_NAMES["$a0"]])
            elif syscall == 11:
                code = registers[REG_NAMES["$a0"]]
                if code == 10:
                    output.append(buffer)
                    buffer = ""
                else:
                    buffer += chr(code)
            elif syscall == 10:
                if buffer:
                    output.append(buffer)
                return "\n".join(output)
            else:
                raise SimError(f"unsupported syscall {syscall}")
            continue

        if op == "li":
            registers[_reg(args[0])] = i32(_operand(args[1]))
        elif op == "move":
            registers[_reg(args[0])] = registers[_reg(args[1])]
        elif op == "la":
            registers[_reg(args[0])] = labels[args[1]]
        elif op in ("lw", "sw"):
            addr = _mem_operand(args[1], registers, labels)
            if addr % 4:
                raise SimError(f"unaligned memory address {addr}")
            if op == "lw":
                registers[_reg(args[0])] = i32(memory.get(addr, 0))
            else:
                memory[addr] = i32(registers[_reg(args[0])])
        elif op == "addi":
            registers[_reg(args[0])] = i32(registers[_reg(args[1])] + _operand(args[2]))
        elif op in ("add", "addu", "sub", "subu", "mul", "slt", "sltu", "xori", "sll", "sllv"):
            dst, lhs, rhs_tok = _reg(args[0]), _reg(args[1]), args[2]
            a = registers[lhs]
            if op == "sll":
                b = int(rhs_tok, 0)
            elif rhs_tok.startswith("$"):
                b = registers[_reg(rhs_tok)]
            else:
                b = int(rhs_tok, 0)
            if op in ("add", "addu"):
                val = i32(a + b)
            elif op in ("sub", "subu"):
                val = i32(a - b)
            elif op == "mul":
                val = i32(a * b)
            elif op == "slt":
                val = int(a < b)
            elif op == "sltu":
                val = int(u32(a) < u32(b))
            elif op == "xori":
                val = i32(a ^ b)
            elif op == "sll":
                val = i32(a << b)
            elif op == "sllv":
                val = i32(a << (b & 31))
            registers[dst] = val
        elif op == "sltiu":
            registers[_reg(args[0])] = int(u32(registers[_reg(args[1])]) < u32(_operand(args[2])))
        elif op == "beq":
            if registers[_reg(args[0])] == registers[_reg(args[1])]:
                pc = labels[args[2]]
        elif op == "bne":
            if registers[_reg(args[0])] != registers[_reg(args[1])]:
                pc = labels[args[2]]
        elif op == "j":
            pc = labels[args[0]]
        elif op == "jal":
            registers[REG_NAMES["$ra"]] = pc
            pc = labels[args[0]]
        elif op == "jr":
            target = registers[_reg(args[0])]
            if target == 0:
                return "\n".join(output)
            pc = target
        else:
            raise SimError(f"unsupported instruction {line!r}")

    raise SimError(f"step limit ({max_steps}) exceeded; possible infinite loop")


def main() -> int:
    parser = argparse.ArgumentParser(description="Run a MIPS32 subset .asm file without MARS.")
    parser.add_argument("asm_file", type=Path)
    parser.add_argument("--out", type=Path, help="Write printed output to this .out file")
    args = parser.parse_args()
    try:
        printed = run_asm(args.asm_file.read_text(encoding="utf-8"))
    except SimError as exc:
        print(f"SIM_ERROR: {exc}", file=sys.stderr)
        return 1
    if args.out:
        args.out.write_text(printed + "\n", encoding="utf-8")
    print(printed)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
