# 814. Binary Tree Pruning

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-tree-pruning/)

## Problem

Remove every subtree that contains no 1 and return the root (or `null`).

**Example**
```
[1,null,0,0,1]      → [1,null,0,null,1]
[1,0,1,0,0,0,1]     → [1,null,1,null,1]
[1,1,0,1,1,0,1,0]   → [1,1,0,1,1,null,1]
```

**Constraints**
* up to `200` nodes with values 0 and 1

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-for-a-1-at-each-node](v1-search-for-a-1-at-each-node/README.md) | Search for a 1 at each node | `O(n · h)` | `O(h)` | [▶ animation](v1-search-for-a-1-at-each-node/animation/index.html) |
| [v2-prune-from-below](v2-prune-from-below/README.md) | Prune from below | `O(n)` | `O(h)` | [▶ animation](v2-prune-from-below/animation/index.html) |
