# 886. Possible Bipartition

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Union Find &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/possible-bipartition/)

## Problem

Split people 1 to `n` into two groups so that no pair in `dislikes` is in the same group. Return whether this is possible.

**Example**
```
n = 4, dislikes = [[1,2],[1,3],[2,4]] → true
n = 3, dislikes = [[1,2],[1,3],[2,3]] → false
```

**Constraints**
* `1 <= n <= 2000`, up to `10^4` pairs

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-colour-the-graph-with-bfs](v1-colour-the-graph-with-bfs/README.md) | Colour the graph with BFS | `O(n + e)` | `O(n + e)` | [▶ animation](v1-colour-the-graph-with-bfs/animation/index.html) |
| [v2-union-the-enemies-of-a-person](v2-union-the-enemies-of-a-person/README.md) | Union the enemies of a person | `O(n + e · α(n))` | `O(n)` | [▶ animation](v2-union-the-enemies-of-a-person/animation/index.html) |
