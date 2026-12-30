# 221. Maximal Square

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximal-square/)

## Problem

Given an `m × n` binary matrix of `'0'` and `'1'`, return the **area** of the largest square containing only `'1'`s.

**Example**
```
1 0 1 0 0
1 0 1 1 1
1 1 1 1 1
1 0 0 1 0   → 4
```

**Constraints**
* `1 <= m, n <= 300`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-widths-from-the-right](v1-widths-from-the-right/README.md) | Widths from the right | `O(m² · n)` | `O(m · n)` | [▶ animation](v1-widths-from-the-right/animation/index.html) |
| [v2-dp-on-square-sides](v2-dp-on-square-sides/README.md) | DP on square sides | `O(m·n)` | `O(m·n)` | [▶ animation](v2-dp-on-square-sides/animation/index.html) |
