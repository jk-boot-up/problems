# 933. Number of Recent Calls

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Queue &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-recent-calls/)

## Problem

Implement `RecentCounter` with `ping(t)`: record a request at time `t` (strictly increasing) and return how many requests happened in the
inclusive range `[t - 3000, t]`.

**Example**
```
ping(1) → 1, ping(100) → 2, ping(3001) → 3, ping(3002) → 3
```

**Constraints**
* `1 <= t <= 10^9`; at most `10^4` calls.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-list-and-binary-search](v1-list-and-binary-search/README.md) | List and binary search | `O(log n)` | `O(n)` | [▶ animation](v1-list-and-binary-search/animation/index.html) |
| [v2-sliding-queue](v2-sliding-queue/README.md) | Sliding queue | `O(1)` | `O(W)` | [▶ animation](v2-sliding-queue/animation/index.html) |
