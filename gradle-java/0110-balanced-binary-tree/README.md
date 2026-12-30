# 110. Balanced Binary Tree

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/balanced-binary-tree/)

## Problem

Return `true` if a binary tree is **height-balanced**: for every node, the heights of its two subtrees differ by at most 1.

**Example**
```
[3,9,20,null,null,15,7]     → true
[1,2,2,3,3,null,null,4,4]   → false
```

**Constraints**
* `0 <= n <= 5000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-measure-heights-at-each-node](v1-measure-heights-at-each-node/README.md) | Measure heights at each node | `O(n log n)` | `O(h)` | [▶ animation](v1-measure-heights-at-each-node/animation/index.html) |
| [v2-height-with-early-exit](v2-height-with-early-exit/README.md) | Height with early exit | `O(n)` | `O(h)` | [▶ animation](v2-height-with-early-exit/animation/index.html) |
