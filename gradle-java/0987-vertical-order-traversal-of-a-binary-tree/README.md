# 987. Vertical Order Traversal of a Binary Tree

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/vertical-order-traversal-of-a-binary-tree/)

## Problem

The root is at `(row 0, col 0)`; children are at `(row + 1, col - 1)` and `(row + 1, col + 1)`. Return the values column by column from left to right, each column from top
to bottom; nodes in the same place are ordered by value.

**Example**
```
[3,9,20,null,null,15,7] → [[9],[3,15],[20],[7]]
[1,2,3,4,5,6,7]         → [[4],[2],[1,5,6],[3],[7]]
```

**Constraints**
* `1 <= number of nodes <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-nested-sorted-maps](v1-nested-sorted-maps/README.md) | Nested sorted maps | `O(n log n)` | `O(n)` | [▶ animation](v1-nested-sorted-maps/animation/index.html) |
| [v2-dfs-coordinates-then-sort](v2-dfs-coordinates-then-sort/README.md) | DFS coordinates, then sort | `O(n log n)` | `O(n)` | [▶ animation](v2-dfs-coordinates-then-sort/animation/index.html) |
