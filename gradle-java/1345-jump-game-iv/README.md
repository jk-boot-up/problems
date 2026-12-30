# 1345. Jump Game IV

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/jump-game-iv/)

## Problem

From index `i` you may go to `i + 1`, `i - 1`, or any `j` with `arr[j] == arr[i]`. Return the smallest number of steps from the first to the last index.

**Example**
```
[100,-23,-23,404,100,23,23,23,3,404] → 3
[7]                                  → 0
[7,6,9,6,9,6,9,7]                    → 1
```

**Constraints**
* `1 <= arr.length <= 5 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-scan-for-equal-values-each-time](v1-scan-for-equal-values-each-time/README.md) | Scan for equal values each time | `O(n²)` | `O(n)` | [▶ animation](v1-scan-for-equal-values-each-time/animation/index.html) |
| [v2-bfs-that-uses-each-value-once](v2-bfs-that-uses-each-value-once/README.md) | BFS that uses each value once | `O(n)` | `O(n)` | [▶ animation](v2-bfs-that-uses-each-value-once/animation/index.html) |
