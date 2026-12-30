# 3484. Design Spreadsheet

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-spreadsheet/)

## Problem

A sheet has columns `A` to `Z` and rows `1` to `rows`. `setCell("B2", v)` stores a value, `resetCell("B2")` sets it to 0, and `getValue("=X+Y")` returns the sum of two operands, each a cell or a non-negative number.

**Example**
```
getValue("=5+7") → 12
setCell("A1", 10), getValue("=A1+6") → 16
setCell("B2", 15), getValue("=A1+B2") → 25
resetCell("A1"), getValue("=A1+B2") → 15
```

**Constraints**
* `1 <= rows <= 1000`, up to `10^4` calls

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-two-dimensional-array](v1-two-dimensional-array/README.md) | Two-dimensional array | `O(1)` | `O(26 · rows)` | [▶ animation](v1-two-dimensional-array/animation/index.html) |
| [v2-map-of-set-cells](v2-map-of-set-cells/README.md) | Map of set cells | `O(1)` | `O(c)` | [▶ animation](v2-map-of-set-cells/animation/index.html) |
