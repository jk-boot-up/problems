# 174. Dungeon Game

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/dungeon-game/)

## Problem

A knight walks from the top-left to the bottom-right room, only right or down. Each room changes his health by `dungeon[r][c]`. His health must always stay at 1 or more. Return the smallest starting health that is enough.

**Example**
```
[[-2,-3,3],[-5,-10,1],[10,30,-5]] → 7
[[0]]                             → 1
```

**Constraints**
* `1 <= m, n <= 200`, `-1000 <= dungeon[r][c] <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-binary-search-the-starting-health](v1-binary-search-the-starting-health/README.md) | Binary search the starting health | `O(m · n · log V)` | `O(n)` | [▶ animation](v1-binary-search-the-starting-health/animation/index.html) |
| [v2-dp-from-the-end](v2-dp-from-the-end/README.md) | DP from the end | `O(m · n)` | `O(n)` | [▶ animation](v2-dp-from-the-end/animation/index.html) |
