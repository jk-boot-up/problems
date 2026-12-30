# 450. Delete Node in a BST

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/delete-node-in-a-bst/)

## Problem

Delete the node with value `key` from a BST (if present) and return the root of the still-valid BST.

**Example**
```
root = [5,3,6,2,4,null,7], key = 3 → [5,4,6,2,null,null,7]  (or [5,2,6,null,4,null,7])
```

**Constraints**
* `0 <= n <= 10^4`; values are unique.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-rebuild-from-the-values](v1-rebuild-from-the-values/README.md) | Rebuild from the values | `O(n)` | `O(n)` | [▶ animation](v1-rebuild-from-the-values/animation/index.html) |
| [v2-recursive-delete-with-successor](v2-recursive-delete-with-successor/README.md) | Recursive delete with successor | `O(h)` | `O(h)` | [▶ animation](v2-recursive-delete-with-successor/animation/index.html) |
