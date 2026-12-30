# 47. Permutations II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/permutations-ii/)

## Problem

`nums` may contain duplicates. Return all **unique** permutations, in any order.

**Example**
```
[1,1,2] → [[1,1,2],[1,2,1],[2,1,1]]
```

**Constraints**
* `1 <= nums.length <= 8`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sorted-backtracking-with-used-flags](v1-sorted-backtracking-with-used-flags/README.md) | Sorted backtracking with used flags | `O(n · n!)` | `O(n)` | [▶ animation](v1-sorted-backtracking-with-used-flags/animation/index.html) |
| [v2-next-permutation](v2-next-permutation/README.md) | Next permutation | `O(n · r)` | `O(1)` | [▶ animation](v2-next-permutation/animation/index.html) |
