# 1557. Minimum Number of Vertices to Reach All Nodes

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-vertices-to-reach-all-nodes/)

## Problem

In a directed graph without cycles, return the smallest set of vertices from which all vertices can be reached, in any order.

**Example**
```
n = 6, [[0,1],[0,2],[2,5],[3,4],[4,2]] → [0,3]
n = 5, [[0,1],[2,1],[3,1],[1,4],[2,4]] → [0,2,3]
```

**Constraints**
* up to `10^5` vertices and edges

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-an-incoming-edge](v1-search-an-incoming-edge/README.md) | Search an incoming edge | `O(n · m)` | `O(1)` | [▶ animation](v1-search-an-incoming-edge/animation/index.html) |
| [v2-vertices-without-incoming-edges](v2-vertices-without-incoming-edges/README.md) | Vertices without incoming edges | `O(n + m)` | `O(n)` | [▶ animation](v2-vertices-without-incoming-edges/animation/index.html) |
