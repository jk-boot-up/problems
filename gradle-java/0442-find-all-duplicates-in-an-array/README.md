# 442. Find All Duplicates in an Array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-all-duplicates-in-an-array/)

## Problem

`nums` has `n` values in `[1, n]`, each appearing once or twice. Return all values that appear twice, in O(n) time and O(1) extra space.

**Example**
```
[4,3,2,7,8,2,3,1] → [2,3],   [1,1,2] → [1],   [1] → []
```

**Constraints**
* `1 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-hash-set](v1-hash-set/README.md) | Hash set | `O(n)` | `O(n)` | [▶ animation](v1-hash-set/animation/index.html) |
| [v2-sign-marking-in-place](v2-sign-marking-in-place/README.md) | Sign marking in place | `O(n)` | `O(1)` | [▶ animation](v2-sign-marking-in-place/animation/index.html) |
