# 1861. Rotating the Box

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rotating-the-box/)

## Problem

A box is a grid of stones `#`, fixed obstacles `*` and empty cells `.`. It is turned 90° clockwise and the stones fall until they hit an obstacle, another stone or the bottom. Return the new `n x m` grid.

**Example**
```
[["#",".","#"]]                      → [["."],["#"],["#"]]
[["#",".","*","."],["#","#","*","."]] → [["#","."],["#","#"],["*","*"],[".","."]]
```

**Constraints**
* `1 <= m, n <= 500`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-rotate-then-let-stones-fall](v1-rotate-then-let-stones-fall/README.md) | Rotate, then let stones fall | `O(m · n²)` | `O(1)` | [▶ animation](v1-rotate-then-let-stones-fall/animation/index.html) |
| [v2-write-each-stone-where-it-lands](v2-write-each-stone-where-it-lands/README.md) | Write each stone where it lands | `O(m · n)` | `O(1)` | [▶ animation](v2-write-each-stone-where-it-lands/animation/index.html) |
