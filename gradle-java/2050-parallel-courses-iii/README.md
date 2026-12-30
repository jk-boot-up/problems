# 2050. Parallel Courses III

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/parallel-courses-iii/)

## Problem

Course `i` takes `time[i - 1]` months. `relations[j] = [a, b]` means `a` must be finished before `b` starts. Any number of courses can run at once. Return the fewest months to finish all.

**Example**
```
n = 3, [[1,3],[2,3]], time = [3,2,5]                         → 8
n = 5, [[1,5],[2,5],[3,5],[3,4],[4,5]], time = [1,2,3,4,5]   → 12
```

**Constraints**
* `1 <= n <= 5 * 10^4`, no cycles

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-memoized-dfs](v1-memoized-dfs/README.md) | Memoized DFS | `O(n + e)` | `O(n + e)` | [▶ animation](v1-memoized-dfs/animation/index.html) |
| [v2-topological-order-with-finish-times](v2-topological-order-with-finish-times/README.md) | Topological order with finish times | `O(n + e)` | `O(n + e)` | [▶ animation](v2-topological-order-with-finish-times/animation/index.html) |
