# 1306. Jump Game III

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/jump-game-iii/)

## Problem

From index `i`, you can jump to `i + arr[i]` or `i - arr[i]` inside the array. Return whether an index with the value 0 can be reached from `start`.

**Example**
```
[4,2,3,0,3,1,2], start = 5 → true
[4,2,3,0,3,1,2], start = 0 → true
[3,0,2,1,2], start = 2     → false
```

**Constraints**
* up to `5 * 10^4` numbers

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion-with-marks-in-the-array](v1-recursion-with-marks-in-the-array/README.md) | Recursion with marks in the array | `O(n)` | `O(n)` | [▶ animation](v1-recursion-with-marks-in-the-array/animation/index.html) |
| [v2-breadth-first-search](v2-breadth-first-search/README.md) | Breadth-first search | `O(n)` | `O(n)` | [▶ animation](v2-breadth-first-search/animation/index.html) |
