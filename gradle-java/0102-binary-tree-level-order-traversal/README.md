# 102. Binary Tree Level Order Traversal

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-tree-level-order-traversal/)

## Problem

Return the level-order traversal of a binary tree's values: left to right, level by level, as a list of lists.

**Example**
```
Input:  [3,9,20,null,null,15,7]
Output: [[3],[9,20],[15,7]]
```

**Constraints**
* `0 <= n <= 2000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion-with-depth](v1-recursion-with-depth/README.md) | Recursion with depth | `O(n)` | `O(h)` | [▶ animation](v1-recursion-with-depth/animation/index.html) |
| [v2-queue-level-by-level](v2-queue-level-by-level/README.md) | Queue, level by level | `O(n)` | `O(w)` | [▶ animation](v2-queue-level-by-level/animation/index.html) |
