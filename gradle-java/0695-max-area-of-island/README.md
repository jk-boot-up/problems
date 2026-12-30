# 695. Max Area of Island

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-area-of-island/)

## Problem

In a binary grid, an island is a group of `1`s connected 4-directionally. Return the area of the largest island (0 if none).

**Example**
```
A grid with islands of sizes 1, 3, 4 and 6 → 6
```

**Constraints**
* `1 <= m, n <= 50`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-breadth-first-search](v1-breadth-first-search/README.md) | Breadth-first search | `O(m · n)` | `O(m · n)` | [▶ animation](v1-breadth-first-search/animation/index.html) |
| [v2-dfs-flood-fill](v2-dfs-flood-fill/README.md) | DFS flood fill | `O(m·n)` | `O(m·n)` | [▶ animation](v2-dfs-flood-fill/animation/index.html) |
