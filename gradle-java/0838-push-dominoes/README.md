# 838. Push Dominoes

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/push-dominoes/)

## Problem

`L` and `R` are dominoes pushed to the left or right at the same time, `.` stands upright. Falling dominoes push their neighbours second by second; if one is hit from both sides at once, it stays upright. Return the final state.

**Example**
```
"RR.L"           → "RR.L"
".L.R...LR..L.." → "LL.RR.LLRRLL.."
```

**Constraints**
* `1 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-second-by-second](v1-second-by-second/README.md) | Second by second | `O(n²)` | `O(n)` | [▶ animation](v1-second-by-second/animation/index.html) |
| [v2-fill-between-two-pushes](v2-fill-between-two-pushes/README.md) | Fill between two pushes | `O(n)` | `O(n)` | [▶ animation](v2-fill-between-two-pushes/animation/index.html) |
