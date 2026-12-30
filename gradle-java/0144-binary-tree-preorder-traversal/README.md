# 144. Binary Tree Preorder Traversal

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-tree-preorder-traversal/)

## Problem

Return the **preorder** traversal (node, left, right) of a binary tree's values.

**Example**
```
[1,null,2,3] → [1,2,3]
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
| [v2-iterative-with-a-stack](v2-iterative-with-a-stack/README.md) | Iterative with a stack | `O(n)` | `O(h)` | [▶ animation](v2-iterative-with-a-stack/animation/index.html) |
| [v3-morris-traversal](v3-morris-traversal/README.md) | Morris traversal | `O(n)` | `O(1)` | [▶ animation](v3-morris-traversal/animation/index.html) |
