# 834. Sum of Distances in Tree

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-distances-in-tree/)

## Problem

A tree has `n` nodes. Return for every node the sum of its distances to all others.

**Example**
```
n = 6, edges = [[0,1],[0,2],[2,3],[2,4],[2,5]] → [8,12,6,10,10,10]
```

**Constraints**
* `1 <= n <= 3 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-from-every-node](v1-search-from-every-node/README.md) | Search from every node | `O(n²)` | `O(n)` | [▶ animation](v1-search-from-every-node/animation/index.html) |
| [v2-move-the-root](v2-move-the-root/README.md) | Move the root | `O(n)` | `O(n)` | [▶ animation](v2-move-the-root/animation/index.html) |
