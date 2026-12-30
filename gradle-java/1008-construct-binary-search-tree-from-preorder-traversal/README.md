# 1008. Construct Binary Search Tree from Preorder Traversal

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/construct-binary-search-tree-from-preorder-traversal/)

## Problem

Build the binary search tree that has the given preorder traversal (root, left subtree, right subtree).

**Example**
```
[8,5,1,7,10,12] → [8,5,10,1,7,null,12]
[1,3]           → [1,null,3]
```

**Constraints**
* up to `100` different values

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-insert-one-by-one](v1-insert-one-by-one/README.md) | Insert one by one | `O(n²)` | `O(1)` | [▶ animation](v1-insert-one-by-one/animation/index.html) |
| [v2-stack-of-open-ancestors](v2-stack-of-open-ancestors/README.md) | Stack of open ancestors | `O(n)` | `O(n)` | [▶ animation](v2-stack-of-open-ancestors/animation/index.html) |
| [v3-recursion-with-an-upper-bound](v3-recursion-with-an-upper-bound/README.md) | Recursion with an upper bound | `O(n)` | `O(n)` | [▶ animation](v3-recursion-with-an-upper-bound/animation/index.html) |
