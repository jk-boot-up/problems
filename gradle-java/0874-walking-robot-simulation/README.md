# 874. Walking Robot Simulation

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Simulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/walking-robot-simulation/)

## Problem

A robot starts at `(0, 0)` facing north. Command -2 turns left, -1 turns right, and 1 to 9 walks that many steps, stopping in front of an obstacle. Return the largest squared distance from the origin ever reached.

**Example**
```
[4,-1,3], no obstacles          → 25
[4,-1,4,-2,4], obstacle (2, 4)  → 65
```

**Constraints**
* up to `10^4` commands and obstacles; an obstacle on the origin only blocks later returns

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sorted-obstacles-per-line](v1-sorted-obstacles-per-line/README.md) | Sorted obstacles per line | `O((c + b) log b)` | `O(b)` | [▶ animation](v1-sorted-obstacles-per-line/animation/index.html) |
| [v2-set-of-obstacles](v2-set-of-obstacles/README.md) | Set of obstacles | `O(c + b)` | `O(b)` | [▶ animation](v2-set-of-obstacles/animation/index.html) |
