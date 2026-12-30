# 85. Maximal Rectangle

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximal-rectangle/)

## Problem

Given a binary matrix of `'0'` and `'1'`, return the area of the largest rectangle containing only `'1'`s.

**Example**
```
1 0 1 0 0
1 0 1 1 1
1 1 1 1 1
1 0 0 1 0   → 6
```

**Constraints**
* `1 <= rows, cols <= 200`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-widths-from-the-right](v1-widths-from-the-right/README.md) | Widths from the right | `O(m² · n)` | `O(m · n)` | [▶ animation](v1-widths-from-the-right/animation/index.html) |
| [v2-row-histograms-monotonic-stack](v2-row-histograms-monotonic-stack/README.md) | Row histograms + monotonic stack | `O(m·n)` | `O(n)` | [▶ animation](v2-row-histograms-monotonic-stack/animation/index.html) |
