# 1028. Recover a Tree From Preorder Traversal

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/recover-a-tree-from-preorder-traversal/)

## Problem

The string lists the nodes of a binary tree in preorder; each value has as many dashes in front of it as its depth. A single child is always a left child. Return the tree.

**Example**
```
"1-2--3--4-5--6--7"    → [1,2,5,3,4,6,7]
"1-2--3---4-5--6---7"  → [1,2,5,3,null,6,null,4,null,7]
```

**Constraints**
* `1 <= nodes <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion-with-a-position](v1-recursion-with-a-position/README.md) | Recursion with a position | `O(n)` | `O(h)` | [▶ animation](v1-recursion-with-a-position/animation/index.html) |
| [v2-stack-of-the-current-path](v2-stack-of-the-current-path/README.md) | Stack of the current path | `O(n)` | `O(h)` | [▶ animation](v2-stack-of-the-current-path/animation/index.html) |
