# 993. Cousins in Binary Tree

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Tree BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/cousins-in-binary-tree/)

## Problem

Two nodes are cousins if they have the same depth but different parents. All values are different. Return whether the nodes with the values `x` and `y` are cousins.

**Example**
```
[1,2,3,4], x = 4, y = 3             → false
[1,2,3,null,4,null,5], x = 5, y = 4 → true
[1,2,3,null,4], x = 2, y = 3        → false
```

**Constraints**
* `2` to `100` nodes

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-depth-and-parent-of-both](v1-depth-and-parent-of-both/README.md) | Depth and parent of both | `O(n)` | `O(h)` | [▶ animation](v1-depth-and-parent-of-both/animation/index.html) |
| [v2-level-by-level](v2-level-by-level/README.md) | Level by level | `O(n)` | `O(n)` | [▶ animation](v2-level-by-level/animation/index.html) |
