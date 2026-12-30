# 1051. Height Checker

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/height-checker/)

## Problem

Return the number of positions where `heights` differs from its sorted order.

**Example**
```
[1,1,4,2,1,3] → 3
[5,1,2,3,4]   → 5
[1,2,3,4,5]   → 0
```

**Constraints**
* `1 <= heights.length, heights[i] <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-a-copy](v1-sort-a-copy/README.md) | Sort a copy | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-a-copy/animation/index.html) |
| [v2-counting-sort](v2-counting-sort/README.md) | Counting sort | `O(n + 100)` | `O(1)` | [▶ animation](v2-counting-sort/animation/index.html) |
