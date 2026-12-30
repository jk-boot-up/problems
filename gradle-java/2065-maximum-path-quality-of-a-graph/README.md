# 2065. Maximum Path Quality of a Graph

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-path-quality-of-a-graph/)

## Problem

A path starts and ends at node 0 and takes at most `maxTime` seconds; nodes and edges can be used several times. Its quality is the sum of the values of all different nodes on it. Return the largest quality. Each node has at most four edges, and each edge takes at least 10 seconds.

**Example**
```
values = [0,32,10,43], [[0,1,10],[1,2,15],[0,3,10]], maxTime = 49 → 75
```

**Constraints**
* up to `1000` nodes and `2000` edges, `10 <= time, maxTime <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-walk-in-all-directions](v1-walk-in-all-directions/README.md) | Walk in all directions | `O(4^(T/10))` | `O(n + m)` | [▶ animation](v1-walk-in-all-directions/animation/index.html) |
| [v2-walk-only-if-there-is-time-to-return](v2-walk-only-if-there-is-time-to-return/README.md) | Walk only if there is time to return | `O(4^(T/10))` | `O(n + m)` | [▶ animation](v2-walk-only-if-there-is-time-to-return/animation/index.html) |
