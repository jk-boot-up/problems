# 1732. Find the Highest Altitude

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-highest-altitude/)

## Problem

A biker starts at altitude 0; `gain[i]` is the change from point `i` to point `i + 1`. Return the highest altitude reached.

**Example**
```
[-5,1,5,0,-7] → 1,   [-4,-3,-2,-1,4,3,2] → 0
```

**Constraints**
* `1 <= n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-store-all-altitudes](v1-store-all-altitudes/README.md) | Store all altitudes | `O(n)` | `O(n)` | [▶ animation](v1-store-all-altitudes/animation/index.html) |
| [v2-running-sum](v2-running-sum/README.md) | Running sum | `O(n)` | `O(1)` | [▶ animation](v2-running-sum/animation/index.html) |
