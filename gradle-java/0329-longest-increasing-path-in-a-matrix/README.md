# 329. Longest Increasing Path in a Matrix

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/)

## Problem

Return the length of the longest strictly increasing path in an integer matrix, moving up, down, left or right.

**Example**
```
[[9,9,4],[6,6,8],[2,1,1]] → 4   (1 → 2 → 6 → 9)
```

**Constraints**
* `1 <= m, n <= 200`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-without-memory](v1-search-without-memory/README.md) | Search without memory | `O(m · n · 2^(m+n))` | `O(m · n)` | [▶ animation](v1-search-without-memory/animation/index.html) |
| [v2-memoized-dfs](v2-memoized-dfs/README.md) | Memoized DFS | `O(m·n)` | `O(m·n)` | [▶ animation](v2-memoized-dfs/animation/index.html) |
