# 1380. Lucky Numbers in a Matrix

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/lucky-numbers-in-a-matrix/)

## Problem

All numbers of the matrix are different. A lucky number is the smallest in its row and the largest in its column. Return all lucky numbers.

**Example**
```
[[3,7,8],[9,11,13],[15,16,17]]     → [15]
[[1,10,4,2],[9,3,8,7],[15,16,17,12]] → [12]
```

**Constraints**
* up to `50 × 50` numbers

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-each-cell](v1-test-each-cell/README.md) | Test each cell | `O(m · n · (m + n))` | `O(1)` | [▶ animation](v1-test-each-cell/animation/index.html) |
| [v2-row-minima-and-column-maxima](v2-row-minima-and-column-maxima/README.md) | Row minima and column maxima | `O(m · n)` | `O(m + n)` | [▶ animation](v2-row-minima-and-column-maxima/animation/index.html) |
