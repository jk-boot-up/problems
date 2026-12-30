# 968. Binary Tree Cameras

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Tree DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-tree-cameras/)

## Problem

A camera on a node monitors that node, its parent and its children. Return the minimum number of cameras that monitor the whole tree.

**Example**
```
[0,0,null,0,0]                  → 1
[0,0,null,0,null,0,null,null,0] → 2
```

**Constraints**
* `1 <= number of nodes <= 1000`, every value is 0

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-tree-dp-with-three-costs](v1-tree-dp-with-three-costs/README.md) | Tree DP with three costs | `O(n)` | `O(h)` | [▶ animation](v1-tree-dp-with-three-costs/animation/index.html) |
| [v2-greedy-from-the-leaves](v2-greedy-from-the-leaves/README.md) | Greedy from the leaves | `O(n)` | `O(h)` | [▶ animation](v2-greedy-from-the-leaves/animation/index.html) |
