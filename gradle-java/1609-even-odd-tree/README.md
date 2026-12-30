# 1609. Even Odd Tree

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/even-odd-tree/)

## Problem

A tree is **Even-Odd** if, with the root at level 0:

* on even levels, all values are **odd** and strictly increasing left to right;
* on odd levels, all values are **even** and strictly decreasing left to right.

Return whether the tree is Even-Odd.

**Example**
```
[1,10,4,3,null,7,9,12,8,6,null,null,2] → true
[5,4,2,3,3,7]                           → false
[5,9,1,3,5,7]                           → false
```

**Constraints**
* `1 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-level-order-checks](v1-level-order-checks/README.md) | Level-order checks | `O(n)` | `O(w)` | [▶ animation](v1-level-order-checks/animation/index.html) |
| [v2-depth-first-search](v2-depth-first-search/README.md) | Depth-first search | `O(n)` | `O(h)` | [▶ animation](v2-depth-first-search/animation/index.html) |
