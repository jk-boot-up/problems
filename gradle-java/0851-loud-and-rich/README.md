# 851. Loud and Rich

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/loud-and-rich/)

## Problem

`richer[i] = [a, b]` means person `a` has more money than `b`; `quiet[x]` is how loud `x` is (small is quiet, all values differ). For each person `x`, return the quietest person among all who certainly have at least as much money as `x`.

**Example**
```
richer = [[1,0],[2,1],[3,1],[3,7],[4,3],[5,3],[6,3]], quiet = [3,2,5,4,6,1,7,0] → [5,5,2,5,4,5,6,7]
```

**Constraints**
* `1 <= n <= 500`, no contradictions

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-topological-order](v1-topological-order/README.md) | Topological order | `O(n + e)` | `O(n + e)` | [▶ animation](v1-topological-order/animation/index.html) |
| [v2-memoized-dfs-to-richer-people](v2-memoized-dfs-to-richer-people/README.md) | Memoized DFS to richer people | `O(n + e)` | `O(n + e)` | [▶ animation](v2-memoized-dfs-to-richer-people/animation/index.html) |
