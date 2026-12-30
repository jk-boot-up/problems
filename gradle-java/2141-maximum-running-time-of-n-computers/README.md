# 2141. Maximum Running Time of N Computers

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-running-time-of-n-computers/)

## Problem

`n` computers must run at the same time. Each needs one battery at any moment, and batteries can be swapped at whole minutes. `batteries[i]` lasts so many minutes in total. Return how many minutes all computers can run.

**Example**
```
n = 2, [3,3,3]   → 4
n = 2, [1,1,1,1] → 2
```

**Constraints**
* `1 <= n <= batteries.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-binary-search-on-the-time](v1-binary-search-on-the-time/README.md) | Binary search on the time | `O(n log V)` | `O(1)` | [▶ animation](v1-binary-search-on-the-time/animation/index.html) |
| [v2-set-aside-batteries-that-are-too-large](v2-set-aside-batteries-that-are-too-large/README.md) | Set aside batteries that are too large | `O(n log n)` | `O(1)` | [▶ animation](v2-set-aside-batteries-that-are-too-large/animation/index.html) |
