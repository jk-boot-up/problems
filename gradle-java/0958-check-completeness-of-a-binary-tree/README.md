# 958. Check Completeness of a Binary Tree

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/check-completeness-of-a-binary-tree/)

## Problem

In a complete binary tree, every level except possibly the last is full, and the last one is filled from the left. Return whether the tree is complete.

**Example**
```
[1,2,3,4,5,6]      → true
[1,2,3,4,5,null,7] → false
```

**Constraints**
* `1 <= number of nodes <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-number-the-places](v1-number-the-places/README.md) | Number the places | `O(n)` | `O(h)` | [▶ animation](v1-number-the-places/animation/index.html) |
| [v2-no-node-after-a-gap](v2-no-node-after-a-gap/README.md) | No node after a gap | `O(n)` | `O(n)` | [▶ animation](v2-no-node-after-a-gap/animation/index.html) |
