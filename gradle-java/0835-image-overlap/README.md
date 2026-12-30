# 835. Image Overlap

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/image-overlap/)

## Problem

Two binary images have the size `n × n`. Move one of them by any number of cells in both directions, without rotating it; ones that leave the image disappear. Return the largest number of places where both images have a 1.

**Example**
```
[[1,1,0],[0,1,0],[0,1,0]], [[0,0,0],[0,1,1],[0,0,1]] → 3
[[0]], [[0]] → 0
```

**Constraints**
* `1 <= n <= 30`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-move-cell-by-cell](v1-move-cell-by-cell/README.md) | Move cell by cell | `O(n⁴)` | `O(1)` | [▶ animation](v1-move-cell-by-cell/animation/index.html) |
| [v2-count-the-difference-vectors](v2-count-the-difference-vectors/README.md) | Count the difference vectors | `O(n² + k₁ · k₂)` | `O(n²)` | [▶ animation](v2-count-the-difference-vectors/animation/index.html) |
| [v3-rows-as-bitmasks](v3-rows-as-bitmasks/README.md) | Rows as bitmasks | `O(n³)` | `O(n)` | [▶ animation](v3-rows-as-bitmasks/animation/index.html) |
