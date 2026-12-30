# 3414. Maximum Score of Non-overlapping Intervals

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-score-of-non-overlapping-intervals/)

## Problem

Each interval is `[left, right, weight]`. Choose at most 4 intervals that do not share any point, with the largest total weight. Return their indices as the lexicographically smallest sorted array.

**Example**
```
[[1,3,2],[4,5,2],[1,5,5],[6,9,3],[6,7,1],[8,9,1]] → [2,3]
```

**Constraints**
* up to `5 * 10^4` intervals

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-choices](v1-try-all-choices/README.md) | Try all choices | `O(n⁴)` | `O(1)` | [▶ animation](v1-try-all-choices/animation/index.html) |
| [v2-best-choice-for-each-number-of-intervals](v2-best-choice-for-each-number-of-intervals/README.md) | Best choice for each number of intervals | `O(n log n)` | `O(n)` | [▶ animation](v2-best-choice-for-each-number-of-intervals/animation/index.html) |
