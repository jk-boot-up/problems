# 2101. Detonate the Maximum Bombs

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/detonate-the-maximum-bombs/)

## Problem

`bombs[i] = [x, y, r]`. A detonating bomb sets off every bomb whose centre is within its radius, and those go on in the same way. Return the most bombs that detonate if you start one.

**Example**
```
[[2,1,3],[6,1,4]]                            → 2
[[1,1,5],[10,10,5]]                          → 1
[[1,2,3],[2,3,1],[3,4,2],[4,5,3],[5,6,4]]    → 5
```

**Constraints**
* up to `100` bombs, values up to `10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-transitive-closure](v1-transitive-closure/README.md) | Transitive closure | `O(n³)` | `O(n²)` | [▶ animation](v1-transitive-closure/animation/index.html) |
| [v2-dfs-from-every-bomb](v2-dfs-from-every-bomb/README.md) | DFS from every bomb | `O(n³)` | `O(n)` | [▶ animation](v2-dfs-from-every-bomb/animation/index.html) |
