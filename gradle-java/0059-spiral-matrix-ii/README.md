# 59. Spiral Matrix II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/spiral-matrix-ii/)

## Problem

Generate an `n × n` matrix filled with `1 .. n²` in clockwise spiral order.

**Example**
```
n = 3 → [[1,2,3],[8,9,4],[7,6,5]]
```

**Constraints**
* `1 <= n <= 20`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-turn-at-obstacles](v1-turn-at-obstacles/README.md) | Turn at obstacles | `O(n²)` | `O(1)` | [▶ animation](v1-turn-at-obstacles/animation/index.html) |
| [v2-shrinking-boundaries](v2-shrinking-boundaries/README.md) | Shrinking boundaries | `O(n²)` | `O(1)` | [▶ animation](v2-shrinking-boundaries/animation/index.html) |
