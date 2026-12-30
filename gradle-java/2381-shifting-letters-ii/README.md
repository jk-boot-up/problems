# 2381. Shifting Letters II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shifting-letters-ii/)

## Problem

`shifts[i] = [start, end, direction]` moves the letters from `start` to `end` (inclusive) one step forward (1) or backward (0) in the alphabet, wrapping around. Return the final string.

**Example**
```
"abc", [[0,1,0],[1,2,1],[0,2,1]] → "ace"
"dztz", [[0,0,0],[1,1,1]]        → "catz"
```

**Constraints**
* up to `5 * 10^4` letters and shifts

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-shift-letter-by-letter](v1-shift-letter-by-letter/README.md) | Shift letter by letter | `O(n · q)` | `O(n)` | [▶ animation](v1-shift-letter-by-letter/animation/index.html) |
| [v2-difference-array](v2-difference-array/README.md) | Difference array | `O(n + q)` | `O(n)` | [▶ animation](v2-difference-array/animation/index.html) |
