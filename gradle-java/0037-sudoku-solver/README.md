# 37. Sudoku Solver

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sudoku-solver/)

## Problem

Fill the empty cells (`'.'`) of a 9×9 Sudoku so that every row, column and 3×3 box contains `1-9` exactly once. The input has exactly
one solution; modify `board` in place.

**Constraints**
* `board` is 9×9; the puzzle has exactly one solution.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-the-next-empty-cell](v1-try-the-next-empty-cell/README.md) | Try the next empty cell | `O(9^E · 27)` | `O(E)` | [▶ animation](v1-try-the-next-empty-cell/animation/index.html) |
| [v2-backtracking-with-bitmasks](v2-backtracking-with-bitmasks/README.md) | Backtracking with bitmasks | `O(9^E)` | `O(E)` | [▶ animation](v2-backtracking-with-bitmasks/animation/index.html) |
