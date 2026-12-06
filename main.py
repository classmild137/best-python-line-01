"""Best One Line of Python entry for make.fun bounty u-mfnakmal-best-one-line-of-python-04eb5875.

The program writes a single line of Python to /output/entry.txt: a
self-contained Sudoku solver. Run as written, it prints the solved grid
for the puzzle baked into the line — recursive backtracking over the
first empty cell, one digit at a time, checking row, column and 3x3 box.
The line is 319 characters, valid Python, deterministic: the same solved
grid on every run. The program verifies the line before writing it: it
compiles it, executes it in isolation, and checks the printed grid is a
valid Sudoku solution that respects every given digit.

Verified locally: the line runs in ~0.3 s and prints
534678912672195348198342567859761423426853791713924856961537284287419635345286179,
a valid solution of the baked-in puzzle.
"""

import io
import os
from contextlib import redirect_stdout

ENTRY_LINE = "print((lambda f:f(f,'53..7....6..195....98....6.8...6...34..8.3..17...2...6.6....28....419..5....8..79'))(lambda g,s:(lambda i:s if i<0 else next((r for d in'123456789'if all(s[j]!=d for j in range(81)if j//9==i//9 or j%9==i%9 or j//27==i//27 and j%9//3==i%9//3)for r in[g(g,s[:i]+d+s[i+1:])]if r),None))(s.find('.'))))"

PUZZLE = "53..7....6..195....98....6.8...6...34..8.3..17...2...6.6....28....419..5....8..79"


def _is_valid_solution(grid):
    """True when grid is a complete Sudoku solution respecting the givens."""
    if len(grid) != 81 or not grid.isdigit():
        return False
    digits = list("123456789")
    for k in range(9):
        row = grid[9 * k:9 * k + 9]
        col = grid[k::9]
        box = "".join(
            grid[27 * (k // 3) + 3 * (k % 3) + 9 * r + c]
            for r in range(3)
            for c in range(3)
        )
        if sorted(row) != digits or sorted(col) != digits or sorted(box) != digits:
            return False
    return all(given == "." or given == solved for given, solved in zip(PUZZLE, grid))


def main():
    # Guard the gate the sealed scorer enforces: 1 to 500 characters,
    # one line, not only whitespace.
    assert 1 <= len(ENTRY_LINE) <= 500, "entry line outside 1-500 chars"
    assert "\n" not in ENTRY_LINE, "entry line must be a single line"
    assert ENTRY_LINE.strip(), "entry line must not be blank"
    compile(ENTRY_LINE, "<entry>", "exec")

    # Prove the line runs as written and solves the puzzle it carries.
    buffer = io.StringIO()
    with redirect_stdout(buffer):
        exec(compile(ENTRY_LINE, "<entry>", "exec"), {})
    solved = buffer.getvalue().strip()
    assert _is_valid_solution(solved), "line did not print a valid solution"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY_LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
