# 106. Construct Binary Tree from Inorder and Postorder Traversal

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal/)

## Problem

Given the `inorder` and `postorder` traversals of a binary tree with **unique** values, build and return the tree.

**Example 1**
```
Input:  inorder = [9,3,15,20,7], postorder = [9,15,7,20,3]
Output: [3,9,20,null,null,15,7]
```

**Example 2**
```
Input:  inorder = [-1], postorder = [-1]
Output: [-1]
```

**Constraints**
* `1 <= n <= 3000`; values are unique.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-cut-the-arrays](v1-cut-the-arrays/README.md) | Cut the arrays | `O(n²)` | `O(n²)` | [▶ animation](v1-cut-the-arrays/animation/index.html) |
| [v2-hash-map-walk-postorder-backwards](v2-hash-map-walk-postorder-backwards/README.md) | Hash map, walk postorder backwards | `O(n)` | `O(n)` | [▶ animation](v2-hash-map-walk-postorder-backwards/animation/index.html) |
