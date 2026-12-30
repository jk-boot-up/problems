# 3071. Minimum Operations to Write the Letter Y on a Grid

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-operations-to-write-the-letter-y-on-a-grid/)

## Problem

In an `n × n` grid (`n` odd) with values 0, 1, 2, the letter Y consists of the two diagonals from the upper corners to the centre and the vertical line from the centre down. All Y cells must be equal, all other cells must be equal, and both values must differ. Return the smallest number of changed cells.

**Example**
```
[[1,2,2],[1,1,0],[0,1,0]]                                   → 3
[[0,1,0,1,0],[2,1,0,1,2],[2,2,2,0,1],[2,2,2,2,2],[2,1,2,2,2]] → 12
```

**Constraints**
* `3 <= n <= 49`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-six-patterns](v1-try-all-six-patterns/README.md) | Try all six patterns | `O(n²)` | `O(1)` | [▶ animation](v1-try-all-six-patterns/animation/index.html) |
| [v2-count-values-inside-and-outside](v2-count-values-inside-and-outside/README.md) | Count values inside and outside | `O(n²)` | `O(1)` | [▶ animation](v2-count-values-inside-and-outside/animation/index.html) |
