# 3203. Find Minimum Diameter After Merging Two Trees

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-minimum-diameter-after-merging-two-trees/)

## Problem

Two trees are given by their edges. Connect one node of the first with one node of the second by a new edge. Return the smallest possible diameter (longest path, in edges) of the result.

**Example**
```
edges1 = [[0,1],[0,2],[0,3]], edges2 = [[0,1]] → 3
```

**Constraints**
* up to `10^5` nodes each

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-from-every-node](v1-search-from-every-node/README.md) | Search from every node | `O(n² + m²)` | `O(n + m)` | [▶ animation](v1-search-from-every-node/animation/index.html) |
| [v2-two-searches-per-tree](v2-two-searches-per-tree/README.md) | Two searches per tree | `O(n + m)` | `O(n + m)` | [▶ animation](v2-two-searches-per-tree/animation/index.html) |
