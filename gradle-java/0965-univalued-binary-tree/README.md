# 965. Univalued Binary Tree

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/univalued-binary-tree/)

## Problem

Return whether all nodes of a binary tree have the same value.

**Example**
```
[1,1,1,1,1,null,1] → true
[2,2,2,5,2]        → false
```

**Constraints**
* `1` to `100` nodes

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-level-by-level](v1-level-by-level/README.md) | Level by level | `O(n)` | `O(n)` | [▶ animation](v1-level-by-level/animation/index.html) |
| [v2-compare-with-the-parent](v2-compare-with-the-parent/README.md) | Compare with the parent | `O(n)` | `O(h)` | [▶ animation](v2-compare-with-the-parent/animation/index.html) |
