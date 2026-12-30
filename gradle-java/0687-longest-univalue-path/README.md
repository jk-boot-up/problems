# 687. Longest Univalue Path

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-univalue-path/)

## Problem

Return the length (number of **edges**) of the longest path in a binary tree where every node has the same value. The path need not pass
through the root.

**Example**
```
[5,4,5,1,1,null,5] → 2
[1,4,5,4,4,null,5] → 2
```

**Constraints**
* `0 <= n <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-measure-at-every-node](v1-measure-at-every-node/README.md) | Measure at every node | `O(n²)` | `O(h)` | [▶ animation](v1-measure-at-every-node/animation/index.html) |
| [v2-dfs-returning-arm-lengths](v2-dfs-returning-arm-lengths/README.md) | DFS returning arm lengths | `O(n)` | `O(h)` | [▶ animation](v2-dfs-returning-arm-lengths/animation/index.html) |
