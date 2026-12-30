# 739. Daily Temperatures

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/daily-temperatures/)

## Problem

For each day, return how many days you must wait for a **warmer** temperature (0 if none).

**Example**
```
[73,74,75,71,69,72,76,73] → [1,1,4,2,1,1,0,0]
```

**Constraints**
* `1 <= n <= 10^5`; `30 <= temperatures[i] <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-look-ahead-from-each-day](v1-look-ahead-from-each-day/README.md) | Look ahead from each day | `O(n²)` | `O(1)` | [▶ animation](v1-look-ahead-from-each-day/animation/index.html) |
| [v2-monotonic-stack](v2-monotonic-stack/README.md) | Monotonic stack | `O(n)` | `O(n)` | [▶ animation](v2-monotonic-stack/animation/index.html) |
