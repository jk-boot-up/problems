# 1339. Maximum Product of Splitted Binary Tree

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-product-of-splitted-binary-tree/)

## Problem

Remove one edge of a binary tree. Return the largest product of the sums of both parts, modulo `10^9 + 7` (first maximize, then take the remainder).

**Example**
```
[1,2,3,4,5,6]                   → 110   (11 · 10)
[1,null,2,3,4,null,null,5,6]    → 90    (15 · 6)
```

**Constraints**
* `2` to `5 * 10^4` nodes, values from `1` to `10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sum-every-part-again](v1-sum-every-part-again/README.md) | Sum every part again | `O(n²)` | `O(n)` | [▶ animation](v1-sum-every-part-again/animation/index.html) |
| [v2-all-subtree-sums](v2-all-subtree-sums/README.md) | All subtree sums | `O(n)` | `O(n)` | [▶ animation](v2-all-subtree-sums/animation/index.html) |
