# 2380. Time Needed to Rearrange a Binary String

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/time-needed-to-rearrange-a-binary-string/)

## Problem

In one second, every occurrence of `"01"` is replaced by `"10"` at the same time. Return after how many seconds no `"01"` is left.

**Example**
```
"0110101" → 4
"11100"   → 0
```

**Constraints**
* `1 <= s.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-replace-second-by-second](v1-replace-second-by-second/README.md) | Replace second by second | `O(n²)` | `O(n)` | [▶ animation](v1-replace-second-by-second/animation/index.html) |
| [v2-arrival-time-of-each-one](v2-arrival-time-of-each-one/README.md) | Arrival time of each one | `O(n)` | `O(1)` | [▶ animation](v2-arrival-time-of-each-one/animation/index.html) |
