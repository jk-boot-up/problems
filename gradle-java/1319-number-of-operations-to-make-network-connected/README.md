# 1319. Number of Operations to Make Network Connected

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Union Find &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-operations-to-make-network-connected/)

## Problem

`n` computers are linked by cables. You may unplug a cable and use it between any two computers. Return the minimum number of moves to connect all, or -1 if it is impossible.

**Example**
```
n = 4, [[0,1],[0,2],[1,2]]             → 1
n = 6, [[0,1],[0,2],[0,3],[1,2],[1,3]] → 2
n = 6, [[0,1],[0,2],[0,3],[1,2]]       → -1
```

**Constraints**
* `1 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-components-with-dfs](v1-count-components-with-dfs/README.md) | Count components with DFS | `O(n + e)` | `O(n + e)` | [▶ animation](v1-count-components-with-dfs/animation/index.html) |
| [v2-count-components](v2-count-components/README.md) | Count components | `O(n + e · α(n))` | `O(n)` | [▶ animation](v2-count-components/animation/index.html) |
