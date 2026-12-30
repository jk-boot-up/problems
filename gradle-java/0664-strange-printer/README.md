# 664. Strange Printer

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/strange-printer/)

## Problem

A printer can print a run of one character per turn, anywhere, over what is already there. Return the minimum number of turns to print `s`.

**Example**
```
"aaabbb" → 2
"aba"    → 2
```

**Constraints**
* `1 <= s.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion-without-a-table](v1-recursion-without-a-table/README.md) | Recursion without a table | `O(3^n)` | `O(n)` | [▶ animation](v1-recursion-without-a-table/animation/index.html) |
| [v2-interval-dp](v2-interval-dp/README.md) | Interval DP | `O(n³)` | `O(n²)` | [▶ animation](v2-interval-dp/animation/index.html) |
