# 1857. Largest Color Value in a Directed Graph

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-color-value-in-a-directed-graph/)

## Problem

Each node of a directed graph has a color (a letter). The value of a path is the count of its most frequent color. Return the largest value of any path, or `-1` if the graph contains a cycle.

**Example**
```
"abaca", [[0,1],[0,2],[2,3],[3,4]] → 3   (0 → 2 → 3 → 4 has three a)
"a", [[0,0]]                       → -1
```

**Constraints**
* up to `10^5` nodes and edges

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-depth-first-search-with-memory](v1-depth-first-search-with-memory/README.md) | Depth-first search with memory | `O(26 · (n + m))` | `O(26 · n + m)` | [▶ animation](v1-depth-first-search-with-memory/animation/index.html) |
| [v2-topological-order-with-26-counters](v2-topological-order-with-26-counters/README.md) | Topological order with 26 counters | `O(26 · (n + m))` | `O(26 · n + m)` | [▶ animation](v2-topological-order-with-26-counters/animation/index.html) |
