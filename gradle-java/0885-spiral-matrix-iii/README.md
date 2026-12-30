# 885. Spiral Matrix III

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Simulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/spiral-matrix-iii/)

## Problem

Start at `(rStart, cStart)` in a grid, facing east, and walk in a clockwise spiral, also outside the grid. Return all cells of the grid in the order in which they are visited.

**Example**
```
rows = 1, cols = 4, start (0,0) → [[0,0],[0,1],[0,2],[0,3]]
```

**Constraints**
* `1 <= rows, cols <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-number-the-cells-by-a-formula](v1-number-the-cells-by-a-formula/README.md) | Number the cells by a formula | `O(rows · cols · log(rows · cols))` | `O(rows · cols)` | [▶ animation](v1-number-the-cells-by-a-formula/animation/index.html) |
| [v2-walk-the-full-spiral](v2-walk-the-full-spiral/README.md) | Walk the full spiral | `O(max(rows, cols)²)` | `O(1)` | [▶ animation](v2-walk-the-full-spiral/animation/index.html) |
