# 2608. Shortest Cycle in a Graph

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-cycle-in-a-graph/)

## Problem

Return the length of the shortest cycle in an undirected graph, or `-1` if there is none.

**Example**
```
n = 7, [[0,1],[1,2],[2,0],[3,4],[4,5],[5,6],[6,3]] → 3
n = 4, [[0,1],[0,2]]                               → -1
```

**Constraints**
* up to `1000` vertices and edges

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-leave-out-each-edge](v1-leave-out-each-edge/README.md) | Leave out each edge | `O(m · (n + m))` | `O(n + m)` | [▶ animation](v1-leave-out-each-edge/animation/index.html) |
| [v2-breadth-first-search-from-each-vertex](v2-breadth-first-search-from-each-vertex/README.md) | Breadth-first search from each vertex | `O(n · (n + m))` | `O(n + m)` | [▶ animation](v2-breadth-first-search-from-each-vertex/animation/index.html) |
