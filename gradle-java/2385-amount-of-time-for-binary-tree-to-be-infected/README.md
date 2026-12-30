# 2385. Amount of Time for Binary Tree to Be Infected

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/amount-of-time-for-binary-tree-to-be-infected/)

## Problem

In a binary tree with unique values an infection starts at the node `start`. Every minute it spreads to all neighbours (children and parent). Return the minutes until the whole tree is infected.

**Example**
```
[1,5,3,null,4,10,6,9,2], start = 3 → 4
[1], start = 1                     → 0
```

**Constraints**
* up to `10^5` nodes

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-turn-the-tree-into-a-graph-and-run-bfs](v1-turn-the-tree-into-a-graph-and-run-bfs/README.md) | Turn the tree into a graph and run BFS | `O(n)` | `O(n)` | [▶ animation](v1-turn-the-tree-into-a-graph-and-run-bfs/animation/index.html) |
| [v2-one-dfs-with-depth-and-distance](v2-one-dfs-with-depth-and-distance/README.md) | One DFS with depth and distance | `O(n)` | `O(h)` | [▶ animation](v2-one-dfs-with-depth-and-distance/animation/index.html) |
