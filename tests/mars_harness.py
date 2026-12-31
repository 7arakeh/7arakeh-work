from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from lexer import Lexer  # noqa: E402
from parser import Parser  # noqa: E402
from codegen import CodeGenerator  # noqa: E402


def compile_source_to_asm(source: str, opt: str = "none") -> str:
    tokens = Lexer(source).tokenize()
    program = Parser(tokens).parse()
    lines = CodeGenerator(opt=opt).generate(program)
    return "\n".join(lines) + "\n"


def run_mars(asm_path: Path, mars_jar: Path, timeout: int = 15) -> tuple[int, str, str]:
    cmd = ["java", "-jar", str(mars_jar), "sm", "nc", str(asm_path)]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    return proc.returncode, proc.stdout, proc.stderr


def find_mars_jar(explicit: str | None) -> Path | None:
    if explicit:
        p = Path(explicit)
        return p if p.exists() else None
    candidates = [
        ROOT / "tools" / "Mars4_5.jar",
        ROOT / "Mars4_5.jar",
        ROOT / "mars.jar",
    ]
    for c in candidates:
        if c.exists():
            return c
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="MARS execution harness for Phase 1")
    parser.add_argument("--mars-jar", help="Path to Mars4_5.jar")
    parser.add_argument("--opt", default="none", help="Optimization flag (default: none)")
    parser.add_argument("--sample", help="Run only one sample file, e.g. sample6.txt")
    args = parser.parse_args()

    jar = find_mars_jar(args.mars_jar)
    if jar is None:
        print("ERROR: Mars4_5.jar not found. Pass --mars-jar <path> or place it in tools/Mars4_5.jar.")
        return 2

    tests_dir = ROOT / "tests"
    samples = [tests_dir / args.sample] if args.sample else sorted(tests_dir.glob("sample*.txt"))
    if not samples:
        print("ERROR: No sample*.txt files found in tests/.")
        return 2

    failures = 0
    with tempfile.TemporaryDirectory() as tmp:
        tmp_dir = Path(tmp)
        for sample in samples:
            if not sample.exists():
                print(f"[MISS] {sample.name}")
                failures += 1
                continue

            source = sample.read_text(encoding="utf-8")
            try:
                asm_text = compile_source_to_asm(source, opt=args.opt)
            except Exception as exc:
                print(f"[COMPILE_FAIL] {sample.name}: {exc}")
                failures += 1
                continue

            asm_path = tmp_dir / f"{sample.stem}.asm"
            asm_path.write_text(asm_text, encoding="utf-8")

            rc, out, err = run_mars(asm_path, jar)
            expected_path = sample.with_suffix(".out")
            actual_out = out.replace("\r\n", "\n").strip()

            if rc != 0:
                print(f"[MARS_FAIL] {sample.name} (rc={rc}): {err.strip()}")
                failures += 1
                continue

            if expected_path.exists():
                expected_out = expected_path.read_text(encoding="utf-8").replace("\r\n", "\n").strip()
                if actual_out != expected_out:
                    print(f"[MISMATCH] {sample.name}\n  expected: {expected_out!r}\n  actual:   {actual_out!r}")
                    failures += 1
                    continue
                print(f"[PASS] {sample.name}")
            else:
                print(f"[RUN ] {sample.name} -> {actual_out!r}")

    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
