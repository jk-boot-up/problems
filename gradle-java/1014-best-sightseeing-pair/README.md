# 1014. Best Sightseeing Pair

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/best-sightseeing-pair/)

## Problem

The score of `i < j` is `values[i] + values[j] + i - j`. Return the largest score.

**Example**
```
[8,1,5,2,6] → 11   (8 + 5 + 0 - 2)
[1,2]       → 2
```

**Constraints**
* `2 <= values.length <= 5 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-score-all-pairs](v1-score-all-pairs/README.md) | Score all pairs | `O(n²)` | `O(1)` | [▶ animation](v1-score-all-pairs/animation/index.html) |
| [v2-keep-the-best-left-spot](v2-keep-the-best-left-spot/README.md) | Keep the best left spot | `O(n)` | `O(1)` | [▶ animation](v2-keep-the-best-left-spot/animation/index.html) |
