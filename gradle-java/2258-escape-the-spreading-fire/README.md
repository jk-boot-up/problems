# 2258. Escape the Spreading Fire

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/escape-the-spreading-fire/)

## Problem

In the grid, 0 is grass, 1 is fire and 2 is a wall. You go from the upper left to the lower right cell, one cell per minute. After each of your moves, the fire spreads to all neighbouring grass cells. The goal may be reached in the same minute as the fire. Return the largest number of minutes you can wait before starting, `-1` if you cannot arrive, or `10^9` if you can wait forever.

**Example**
```
[[0,0,0,0],[0,1,2,0],[0,2,0,0]] → -1
[[0,0,0],[2,2,0],[1,2,0]]       → 1000000000
```

**Constraints**
* up to `2 * 10^4` cells

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-binary-search-over-the-waiting-time](v1-binary-search-over-the-waiting-time/README.md) | Binary search over the waiting time | `O(m · n · log(m · n))` | `O(m · n)` | [▶ animation](v1-binary-search-over-the-waiting-time/animation/index.html) |
| [v2-compare-two-arrival-times](v2-compare-two-arrival-times/README.md) | Compare two arrival times | `O(m · n)` | `O(m · n)` | [▶ animation](v2-compare-two-arrival-times/animation/index.html) |
