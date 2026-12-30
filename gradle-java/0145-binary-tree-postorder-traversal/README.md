# 145. Binary Tree Postorder Traversal

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-tree-postorder-traversal/)

## Problem

Return the **postorder** traversal (left, right, node) of a binary tree's values.

**Example**
```
[1,null,2,3] → [3,2,1]
```

**Constraints**
* `0 <= n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion](v1-recursion/README.md) | Recursion | `O(n)` | `O(h)` | [▶ animation](v1-recursion/animation/index.html) |
| [v2-reversed-modified-preorder](v2-reversed-modified-preorder/README.md) | Reversed modified preorder | `O(n)` | `O(h)` | [▶ animation](v2-reversed-modified-preorder/animation/index.html) |
| [v3-remember-the-last-written-node](v3-remember-the-last-written-node/README.md) | Remember the last written node | `O(n)` | `O(h)` | [▶ animation](v3-remember-the-last-written-node/animation/index.html) |
