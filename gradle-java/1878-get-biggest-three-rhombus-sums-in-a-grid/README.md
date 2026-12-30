# 1878. Get Biggest Three Rhombus Sums in a Grid

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/get-biggest-three-rhombus-sums-in-a-grid/)

## Problem

A rhombus is a square turned by 45 degrees with its corners in cells of the grid; its sum contains only the border. A single cell is a rhombus of size 0. Return the three largest different sums in descending order, or all if there are fewer.

**Example**
```
[[1,2,3],[4,5,6],[7,8,9]] → [20,9,8]
[[7,7,7]]                 → [7]
```

**Constraints**
* up to `50 × 50` values

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-walk-around-each-rhombus](v1-walk-around-each-rhombus/README.md) | Walk around each rhombus | `O(m · n · min(m, n)²)` | `O(1)` | [▶ animation](v1-walk-around-each-rhombus/animation/index.html) |
| [v2-diagonal-prefix-sums](v2-diagonal-prefix-sums/README.md) | Diagonal prefix sums | `O(m · n · min(m, n))` | `O(m · n)` | [▶ animation](v2-diagonal-prefix-sums/animation/index.html) |
