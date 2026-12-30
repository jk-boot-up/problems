# 529. Minesweeper

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minesweeper/)

## Problem

`M` is a hidden mine, `E` a hidden empty cell. Clicking a mine turns it into `X`. Clicking an empty cell shows the number of mines around it (`1`–`8`), or `B` if there are none; in that case all hidden neighbours are revealed in the same way. Return the board after one click.

**Example**
```
EEEEE         B1E1B
EEMEE  click  B1M1B
EEEEE  (3,0)  B111B
EEEEE   →     BBBBB
```

**Constraints**
* `1 <= m, n <= 50`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-bfs-with-a-queue](v1-bfs-with-a-queue/README.md) | BFS with a queue | `O(m · n)` | `O(m · n)` | [▶ animation](v1-bfs-with-a-queue/animation/index.html) |
| [v2-dfs-from-the-click](v2-dfs-from-the-click/README.md) | DFS from the click | `O(m · n)` | `O(m · n)` | [▶ animation](v2-dfs-from-the-click/animation/index.html) |
