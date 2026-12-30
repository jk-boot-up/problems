# 1372. Longest ZigZag Path in a Binary Tree

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-zigzag-path-in-a-binary-tree/)

## Problem

A zigzag path alternates between left and right child moves. Its length is the number of edges. Return the longest zigzag path in the tree.

**Example**
```
[1,null,1,1,1,null,null,1,1,null,1,null,null,null,1] → 3
[1,1,1,null,1,null,null,1,1,null,1]                  → 4
```

**Constraints**
* `1 <= n <= 5 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-walk-from-every-node](v1-walk-from-every-node/README.md) | Walk from every node | `O(n · h)` | `O(h)` | [▶ animation](v1-walk-from-every-node/animation/index.html) |
| [v2-dfs-with-two-lengths](v2-dfs-with-two-lengths/README.md) | DFS with two lengths | `O(n)` | `O(h)` | [▶ animation](v2-dfs-with-two-lengths/animation/index.html) |
