# Constant Folding (`--opt cf`) — Owner: Khalil al-haj

Individual optimization (Part 2). Source: `optimizations/cf.py`; wired through the
`OPTIMIZATIONS` registry in `compiler.py` as an AST pass (`("ast", "optimizations.cf", "optimize_ast")`).

## 0. Provenance: what was already there vs. what I contributed

To keep git history and ownership unambiguous:

- **Starter implementation (admin `maahmad23`, commit `1217ad3`, Dec 10):** the
  original 110-line `optimizations/cf.py` — bottom-up AST walk, `deepcopy` of the
  program, `expressions_folded` metric, folding of `+`, `-`, `*`, six comparisons,
  and constant-condition ternaries across all AST statement types.
- **My own-account contributions (`Khlyl al-haj`, branch `khlyl-cf-phase2`):**
  1. `c57fabb` — MIPS32 signed-range guard (`INT32_MIN`/`INT32_MAX`, `_in_int32`,
     `_eval_binary` now returns `None` on out-of-range results so overflowing
     expressions stay in the AST instead of emitting an invalid `li` or diverging
     from MIPS `add`/`sub`), constant `<<` folding with 0..31 shift bounds, and
     `tests/test_cf.py` (9 unit tests).
  2. `c3525b7` — second pass metric `literals_absorbed` (2 per `BinaryOp` fold,
     1 per constant `TernaryOp` condition), surfaced by `--stats` and asserted in
     unit tests.
  3. `9a0229b` — rewrote `tests/sample1.txt` and `tests/sample2.txt` as CF-exercising
     test cases with committed baseline/CF `.asm` and `.out` deliverables, plus
     re-baselined `tests/baseline_manifest.json`.
  4. `2fe316a` — `tests/mips_sim.py` and `tests/test_equivalence.py` for
     MARS-free output-equivalence verification on all 10 group samples.
  5. `9a95fd2`, plus this doc — report section (algorithm, safety, metrics, results,
     discussion Q&A) and provenance record.

So I **extended, hardened, tested, measured, and documented** the starter CF pass
rather than writing the original file from scratch; `git log -- optimizations/cf.py`
shows both the admin's original commit and my two own-account commits on the file.

## 1. What the pass does

Constant folding evaluates constant subexpressions at compile time and replaces
them with a single `NumberLit`, so the generated MIPS program never computes them
at runtime. The pass walks the AST **bottom-up** (children before parent), so
nested expressions collapse in one traversal: `4 * 5 + 2` → `20 + 2` → `22`.

Covered operators: `+`, `-`, `*`, `<<`, and all six comparisons (`<`, `>`, `<=`,
`>=`, `==`, `!=`). A `TernaryOp` whose condition folds to a constant is replaced
by the chosen branch. Folding runs in every AST location: variable initializers,
assignments (including array indices), `if`/`while`/`for` conditions and bodies,
`print`, `return`, array accesses, and function-call arguments — including inside
function bodies.

`optimize_ast(program)` deep-copies the input AST before rewriting, leaving the
parser's tree untouched for baseline compilation and other passes.

## 2. Why it is safe

- **Only constant operands are evaluated.** Any expression containing a `Var` or
  a `FuncCall` is left intact (function-call *arguments* are folded, never the
  call itself), so no side effects are removed or reordered.
- **32-bit MIPS32 guard.** Python integers are unbounded, but MIPS `add`/`sub`
  trap on signed 32-bit overflow and `li` cannot load an out-of-range immediate.
  `_eval_binary` returns `None` unless the result fits `[-2**31, 2**31 - 1]`; the
  expression stays in the AST and codegen executes the original MIPS operation.
  This keeps folded output identical to baseline even at the integer boundary.
- **Shift bounds.** `<<` folds only for shift amounts `0..31`, matching `sll`.
- **Structural equivalence.** Folding a comparison yields `0`/`1` exactly as
  `slt`/`subu`/`sltiu`/`sltu` do, and a constant condition selects the same
  branch the `beq $t0, $zero` would have taken.

## 3. Metrics

| Metric | Kind | Definition |
|---|---|---|
| `expressions_folded` | what the pass did | Number of constant subexpressions replaced by one `NumberLit` (printed by `--stats`) |
| `literals_absorbed` | what the pass did | Number of `NumberLit` operand nodes consumed by fold decisions (2 per `BinaryOp` fold, 1 per constant `TernaryOp` condition) |
| Instructions in `.asm` | shared output-code metric | Real `.text` instruction lines (no labels, directives, comments, blanks); reduction % = `(baseline - cf) / baseline * 100` |

The first two come from `optimizations/cf.py` and appear under `--opt cf --stats`;
the shared metric comes from `count_mips_instructions` in `compiler.py`.

## 4. Before / after example (`tests/sample1.txt`)

Source line: `print(4 * 5 + 2);`

Baseline (`sample1_output.asm`) emits the whole expression tree onto the stack
and computes it at runtime:

```mips
li $t0, 4
addi $sp, $sp, -4
sw $t0, 0($sp)
li $t0, 5
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $t1, 0($sp)
addi $sp, $sp, 4
lw $t0, 0($sp)
addi $sp, $sp, 4
mul $t2, $t0, $t1
addi $sp, $sp, -4
sw $t2, 0($sp)
li $t0, 2
...  # pop, add, push, then print
```

With `--opt cf` (`sample1_output_cf.asm`), the entire expression becomes one value:

```mips
li $t0, 22
addi $sp, $sp, -4
sw $t0, 0($sp)
lw $a0, 0($sp)
addi $sp, $sp, 4
li $v0, 1
```

`sample1` prints `22, 48, 21, 42, 100, 222, 40` in both configurations; its
instruction count drops from **305 to 116 (62.0%)** with **17 folds / 31 literals absorbed**.

## 5. Results on all 10 group test cases

| Sample | Baseline | `--opt cf` | Reduction | `expressions_folded` | `literals_absorbed` |
|---|---:|---:|---:|---:|---:|
| `sample1.txt` (Khalil) | 305 | 116 | 62.0% | 17 | 31 |
| `sample2.txt` (Khalil) | 307 | 227 | 26.1% | 8 | 16 |
| `sample3.txt` | 73 | 73 | 0.0% | 0 | 0 |
| `sample4.txt` | 74 | 74 | 0.0% | 0 | 0 |
| `sample5.txt` | 88 | 88 | 0.0% | 0 | 0 |
| `sample6.txt` | 54 | 54 | 0.0% | 0 | 0 |
| `sample7.txt` | 50 | 50 | 0.0% | 0 | 0 |
| `sample8.txt` | 54 | 34 | 37.0% | 2 | 4 |
| `sample9.txt` | 41 | 41 | 0.0% | 0 | 0 |
| `sample10.txt` | 60 | 60 | 0.0% | 0 | 0 |

**Analysis:** CF wins when constant literals meet an operator (`sample1`, `sample2`,
`sample8`, where `2 + 3 * 4` collapses to `14`). It does nothing on `sample3`–`7`,
`sample9`, `sample10` because their arithmetic involves variables only — folding
variable-dependent expressions is *not* CF's job (that belongs to constant
propagation / algebraic simplification). Our own `sample1` and `sample2` also
include variable-dependent expressions (`n * (2 + 3)`, `n * 3 + 2`) that must
**not** fold, showing the pass does not over-fire.

## 6. Verification

```bash
python -m unittest discover -s tests -p 'test_*.py' -v   # 21 tests, incl. CF unit tests + equivalence
python tests/run_checks.py                               # 10 samples x 6 configs = 60 identical
python compiler.py tests/sample1.txt -o out.asm --opt none --stats
python compiler.py tests/sample1.txt -o out_cf.asm --opt cf --stats
```

`tests/test_equivalence.py` runs **baseline vs `--opt cf` on all 10 group samples**
through `tests/mips_sim.py` (a small Python MIPS32 subset interpreter) and checks
printed output equality; `tests/sample1.out` and `tests/sample2.out` pin the
expected output for `tests/mars_harness.py`.

**MARS status:** `Mars4_5.jar` was not available in this environment, so MARS
itself has not been run yet. Once a teammate supplies the jar, run the official
check for every configuration:

```bash
python tests/mars_harness.py --mars-jar tools/Mars4_5.jar --opt none
python tests/mars_harness.py --mars-jar tools/Mars4_5.jar --opt cf
```

## 7. Discussion prep — questions the doctors may ask

1. **How does the pass plug in?** `compiler.py` declares `OPTIMIZATIONS["cf"] = ("ast", "optimizations.cf", "optimize_ast")`. After lexing, parsing, and semantic analysis, the driver lazily imports the module and calls `optimize_ast(ast)`, which returns the rewritten AST plus metrics; codegen then emits MIPS from that AST.
2. **Why is folding safe with respect to program output?** Only pure constant expressions are replaced; no I/O, memory writes, or function calls are eliminated. The 32-bit guard prevents Python's unbounded integers from producing values MIPS `add`/`sub`/`li` cannot handle.
3. **What is the difference between CF and constant propagation?** CF folds expressions whose operands are *already* literals; CP replaces variable uses with known constants. CP can create new folding opportunities, but CF never guesses variable values.
4. **Why did some samples show 0% reduction?** Their expressions depend on variables; there is nothing constant to fold. A pass that reports no gain honestly is preferable to an unsafe rewrite.
5. **How did you measure improvement?** Two pass-specific metrics (`expressions_folded`, `literals_absorbed`) plus the group's shared instruction-line count and reduction %, reported in the table above; correctness is checked by comparing printed output against baseline on all 10 samples.
6. **What happens on overflow?** The folded value must fit signed 32-bit; otherwise the original `BinaryOp` remains and MIPS executes it exactly as in the baseline.
