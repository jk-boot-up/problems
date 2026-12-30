# 99. Recover Binary Search Tree

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/recover-binary-search-tree/)

## Problem

Exactly two nodes of a BST had their values swapped by mistake. Recover the tree **without changing its structure**.

**Example**
```
[1,3,null,null,2] → [3,1,null,null,2]
[3,1,4,null,null,2] → [2,1,4,null,null,3]
```

**Constraints**
* `2 <= n <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-the-values](v1-sort-the-values/README.md) | Sort the values | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-the-values/animation/index.html) |
| [v2-in-order-scan-for-inversions](v2-in-order-scan-for-inversions/README.md) | In-order scan for inversions | `O(n)` | `O(h)` | [▶ animation](v2-in-order-scan-for-inversions/animation/index.html) |
