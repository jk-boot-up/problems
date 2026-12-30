# 815. Bus Routes

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/bus-routes/)

## Problem

`routes[i]` lists the stops that bus `i` repeats forever. Starting at stop `source`, return the fewest buses you must take to reach stop `target`,
or `-1`.

**Example**
```
routes = [[1,2,7],[3,6,7]], source = 1, target = 6                          → 2
routes = [[7,12],[4,5,15],[6],[15,19],[9,12,13]], source = 15, target = 12  → -1
```

**Constraints**
* up to `500` routes, `sum(routes[i].length) <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-relax-the-cost-of-every-stop](v1-relax-the-cost-of-every-stop/README.md) | Relax the cost of every stop | `O(B · L)` | `O(L)` | [▶ animation](v1-relax-the-cost-of-every-stop/animation/index.html) |
| [v2-bfs-over-buses](v2-bfs-over-buses/README.md) | BFS over buses | `O(L)` | `O(L)` | [▶ animation](v2-bfs-over-buses/animation/index.html) |
