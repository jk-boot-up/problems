# 790. Domino and Tromino Tiling

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/domino-and-tromino-tiling/)

## Problem

Count the ways to tile a `2 × n` board with `2 × 1` dominoes and L-shaped trominoes (both may be rotated). Return the count modulo
`10^9 + 7`.

**Example**
```
n = 3 → 5,   n = 1 → 1
```

**Constraints**
* `1 <= n <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-full-and-partial-boards](v1-full-and-partial-boards/README.md) | Full and partial boards | `O(n)` | `O(n)` | [▶ animation](v1-full-and-partial-boards/animation/index.html) |
| [v2-linear-recurrence](v2-linear-recurrence/README.md) | Linear recurrence | `O(n)` | `O(n)` | [▶ animation](v2-linear-recurrence/animation/index.html) |
