# 90. Subsets II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/subsets-ii/)

## Problem

`nums` may contain duplicates. Return all **distinct** subsets, in any order.

**Example**
```
[1,2,2] → [[],[1],[1,2],[1,2,2],[2],[2,2]]
```

**Constraints**
* `1 <= nums.length <= 10`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-all-selections-and-a-set](v1-all-selections-and-a-set/README.md) | All selections and a set | `O(n · 2ⁿ · n)` | `O(n · 2ⁿ)` | [▶ animation](v1-all-selections-and-a-set/animation/index.html) |
| [v2-sorted-backtracking-with-skips](v2-sorted-backtracking-with-skips/README.md) | Sorted backtracking with skips | `O(n · 2ⁿ)` | `O(n)` | [▶ animation](v2-sorted-backtracking-with-skips/animation/index.html) |
