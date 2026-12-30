# 2161. Partition Array According to Given Pivot

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/partition-array-according-to-given-pivot/)

## Problem

Rearrange `nums`: first all numbers below `pivot`, then those equal to it, then the larger ones. Smaller and larger numbers keep their relative order.

**Example**
```
[9,12,5,10,14,3,10], pivot = 10 → [9,5,3,10,10,12,14]
[-3,4,3,2], pivot = 2           → [-3,2,4,3]
```

**Constraints**
* up to `10^5` numbers

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-three-passes](v1-three-passes/README.md) | Three passes | `O(n)` | `O(n)` | [▶ animation](v1-three-passes/animation/index.html) |
| [v2-fill-from-both-ends](v2-fill-from-both-ends/README.md) | Fill from both ends | `O(n)` | `O(n)` | [▶ animation](v2-fill-from-both-ends/animation/index.html) |
