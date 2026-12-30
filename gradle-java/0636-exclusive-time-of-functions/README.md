# 636. Exclusive Time of Functions

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/exclusive-time-of-functions/)

## Problem

A single-threaded CPU runs `n` functions. A log line `"id:start:t"` means function `id` starts at the beginning of time `t`; `"id:end:t"` means it ends at the end of time `t`. Calls may nest and recurse. Return the exclusive time of each function,
without the calls it makes.

**Example**
```
n = 2, ["0:start:0","1:start:2","1:end:5","0:end:6"] → [3,4]
n = 1, ["0:start:0","0:start:2","0:end:5","0:start:6","0:end:6","0:end:7"] → [8]
```

**Constraints**
* `1 <= n <= 100`, `2 <= logs.length <= 500`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-subtract-the-time-of-the-children](v1-subtract-the-time-of-the-children/README.md) | Subtract the time of the children | `O(m)` | `O(m)` | [▶ animation](v1-subtract-the-time-of-the-children/animation/index.html) |
| [v2-stack-with-the-time-of-the-last-event](v2-stack-with-the-time-of-the-last-event/README.md) | Stack with the time of the last event | `O(m)` | `O(m)` | [▶ animation](v2-stack-with-the-time-of-the-last-event/animation/index.html) |
