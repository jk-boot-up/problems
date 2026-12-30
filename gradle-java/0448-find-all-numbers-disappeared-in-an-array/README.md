# 448. Find All Numbers Disappeared in an Array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/)

## Problem

`nums` has `n` values in `[1, n]`. Return every number in `[1, n]` that does not appear.

**Example**
```
[4,3,2,7,8,2,3,1] → [5,6],   [1,1] → [2]
```

**Constraints**
* `1 <= n <= 10^5`

**Follow-up:** no extra space (the output does not count).

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-mark-the-numbers-in-a-table](v1-mark-the-numbers-in-a-table/README.md) | Mark the numbers in a table | `O(n)` | `O(n)` | [▶ animation](v1-mark-the-numbers-in-a-table/animation/index.html) |
| [v2-sign-marking-in-place](v2-sign-marking-in-place/README.md) | Sign marking in place | `O(n)` | `O(1)` | [▶ animation](v2-sign-marking-in-place/animation/index.html) |
