# 1931. Painting a Grid With Three Different Colors

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/painting-a-grid-with-three-different-colors/)

## Problem

Colour every cell of an `m × n` grid red, green or blue so that neighbouring cells differ. Return the number of ways modulo `10^9 + 7`.

**Example**
```
m = 1, n = 1 → 3
m = 1, n = 2 → 6
m = 5, n = 5 → 580986
```

**Constraints**
* `1 <= m <= 5`, `1 <= n <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-cell-by-cell-with-a-profile](v1-cell-by-cell-with-a-profile/README.md) | Cell by cell with a profile | `O(m · n · 3^m)` | `O(3^m)` | [▶ animation](v1-cell-by-cell-with-a-profile/animation/index.html) |
| [v2-one-column-at-a-time](v2-one-column-at-a-time/README.md) | One column at a time | `O(n · C²)` | `O(C²)` | [▶ animation](v2-one-column-at-a-time/animation/index.html) |
