# 119. Pascal's Triangle II

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/pascals-triangle-ii/)

## Problem

Return row `rowIndex` (0-based) of Pascal's triangle.

**Example**
```
3 → [1,3,3,1],   0 → [1],   1 → [1,1]
```

**Constraints**
* `0 <= rowIndex <= 33`

**Follow-up:** O(rowIndex) extra space.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-build-the-whole-triangle](v1-build-the-whole-triangle/README.md) | Build the whole triangle | `O(k²)` | `O(k²)` | [▶ animation](v1-build-the-whole-triangle/animation/index.html) |
| [v2-one-row-updated-right-to-left](v2-one-row-updated-right-to-left/README.md) | One row, updated right to left | `O(k²)` | `O(k)` | [▶ animation](v2-one-row-updated-right-to-left/animation/index.html) |
| [v3-direct-formula](v3-direct-formula/README.md) | Direct formula | `O(k)` | `O(k)` | [▶ animation](v3-direct-formula/animation/index.html) |
