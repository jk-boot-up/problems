# 1926. Nearest Exit from Entrance in Maze

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/nearest-exit-from-entrance-in-maze/)

## Problem

In a maze of `'.'` (empty) and `'+'` (wall), starting at `entrance`, return the number of steps to the nearest **exit**: an empty cell on the
border that is not the entrance. Return `-1` if none is reachable.

**Example**
```
maze = [["+","+",".","+"],[".",".",".","+"],["+","+","+","."]], entrance = [1,2] → 1
maze = [["+","+","+"],[".",".","."],["+","+","+"]], entrance = [1,0]             → 2
```

**Constraints**
* `1 <= m, n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-from-all-exits](v1-search-from-all-exits/README.md) | Search from all exits | `O(m · n)` | `O(m · n)` | [▶ animation](v1-search-from-all-exits/animation/index.html) |
| [v2-bfs-from-the-entrance](v2-bfs-from-the-entrance/README.md) | BFS from the entrance | `O(m·n)` | `O(m·n)` | [▶ animation](v2-bfs-from-the-entrance/animation/index.html) |
