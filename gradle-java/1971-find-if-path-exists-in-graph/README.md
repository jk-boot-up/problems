# 1971. Find if Path Exists in Graph

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Union Find &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-if-path-exists-in-graph/)

## Problem

Given an undirected graph with `n` nodes and a list of edges, return whether there is a path from `source` to `destination`.

**Example**
```
n = 3, edges = [[0,1],[1,2],[2,0]], source = 0, destination = 2 → true
n = 6, edges = [[0,1],[0,2],[3,5],[5,4],[4,3]], source = 0, destination = 5 → false
```

**Constraints**
* `1 <= n <= 2 * 10^5`, up to `2 * 10^5` edges

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-breadth-first-search](v1-breadth-first-search/README.md) | Breadth-first search | `O(n + E)` | `O(n + E)` | [▶ animation](v1-breadth-first-search/animation/index.html) |
| [v2-union-find](v2-union-find/README.md) | Union–find | `O((n + E) · α(n))` | `O(n)` | [▶ animation](v2-union-find/animation/index.html) |
