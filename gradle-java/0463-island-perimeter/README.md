# 463. Island Perimeter

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/island-perimeter/)

## Problem

A grid of `1` (land) and `0` (water) contains exactly one island with no lakes. Return the island's perimeter.

**Example**
```
0 1 0 0
1 1 1 0    → 16
0 1 0 0
1 1 0 0
```

**Constraints**
* `1 <= rows, cols <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-look-at-all-four-sides](v1-look-at-all-four-sides/README.md) | Look at all four sides | `O(m · n)` | `O(1)` | [▶ animation](v1-look-at-all-four-sides/animation/index.html) |
| [v2-count-cells-and-shared-edges](v2-count-cells-and-shared-edges/README.md) | Count cells and shared edges | `O(mn)` | `O(1)` | [▶ animation](v2-count-cells-and-shared-edges/animation/index.html) |
