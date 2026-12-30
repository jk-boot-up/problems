# 1331. Rank Transform of an Array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rank-transform-of-an-array/)

## Problem

Replace each element by its rank: the smallest value has rank 1, larger values have larger ranks, equal values the same, and ranks are as small as possible.

**Example**
```
[40,10,20,30] → [4,1,2,3]
[100,100,100] → [1,1,1]
```

**Constraints**
* `0 <= arr.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-smaller-values](v1-count-smaller-values/README.md) | Count smaller values | `O(n²)` | `O(n)` | [▶ animation](v1-count-smaller-values/animation/index.html) |
| [v2-sort-and-number-the-values](v2-sort-and-number-the-values/README.md) | Sort and number the values | `O(n log n)` | `O(n)` | [▶ animation](v2-sort-and-number-the-values/animation/index.html) |
