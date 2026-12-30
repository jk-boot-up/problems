# 1448. Count Good Nodes in Binary Tree

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-good-nodes-in-binary-tree/)

## Problem

A node is **good** if no node on the path from the root to it has a greater value. Return the number of good nodes.

**Example**
```
[3,1,4,3,null,1,5] → 4,   [3,3,null,4,2] → 3,   [1] → 1
```

**Constraints**
* `1 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-with-all-ancestors](v1-compare-with-all-ancestors/README.md) | Compare with all ancestors | `O(n · h)` | `O(h)` | [▶ animation](v1-compare-with-all-ancestors/animation/index.html) |
| [v2-dfs-with-path-maximum](v2-dfs-with-path-maximum/README.md) | DFS with path maximum | `O(n)` | `O(h)` | [▶ animation](v2-dfs-with-path-maximum/animation/index.html) |
| [v3-stack-of-nodes-and-maxima](v3-stack-of-nodes-and-maxima/README.md) | Stack of nodes and maxima | `O(n)` | `O(h)` | [▶ animation](v3-stack-of-nodes-and-maxima/animation/index.html) |
