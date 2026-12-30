# 2768. Number of Black Blocks

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-black-blocks/)

## Problem

Some cells of an `m x n` grid are black. A block is a 2 × 2 square. Return an array of size 5 whose entry `i` is the number of blocks with exactly `i` black cells.

**Example**
```
m = 3, n = 3, [[0,0]]             → [3,1,0,0,0]
m = 3, n = 3, [[0,0],[1,1],[0,2]] → [0,2,2,0,0]
```

**Constraints**
* `2 <= m, n <= 10^5`, up to `10^4` black cells

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-look-at-every-block](v1-look-at-every-block/README.md) | Look at every block | `O(m · n)` | `O(c)` | [▶ animation](v1-look-at-every-block/animation/index.html) |
| [v2-count-only-touched-blocks](v2-count-only-touched-blocks/README.md) | Count only touched blocks | `O(c)` | `O(c)` | [▶ animation](v2-count-only-touched-blocks/animation/index.html) |
