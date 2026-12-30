# 783. Minimum Distance Between BST Nodes

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Search Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-distance-between-bst-nodes/)

## Problem

Return the minimum difference between the values of any two different nodes of a BST.

**Example**
```
[4,2,6,1,3] → 1,   [1,0,48,null,null,12,49] → 1
```

**Constraints**
* `2 <= n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sorted-list](v1-sorted-list/README.md) | Sorted list | `O(n)` | `O(n)` | [▶ animation](v1-sorted-list/animation/index.html) |
| [v2-in-order-with-previous-value](v2-in-order-with-previous-value/README.md) | In-order with previous value | `O(n)` | `O(h)` | [▶ animation](v2-in-order-with-previous-value/animation/index.html) |
