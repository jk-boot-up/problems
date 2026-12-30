# 390. Elimination Game

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/elimination-game/)

## Problem

From the list `1 … n`, remove the first number and every second one after it, from left to right. Then do the same from right to left, and so on, until one number is left. Return it.

**Example**
```
n = 9 → 6
n = 1 → 1
```

**Constraints**
* `1 <= n <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-remove-them-really](v1-remove-them-really/README.md) | Remove them really | `O(n)` | `O(n)` | [▶ animation](v1-remove-them-really/animation/index.html) |
| [v2-track-only-the-first-number](v2-track-only-the-first-number/README.md) | Track only the first number | `O(log n)` | `O(1)` | [▶ animation](v2-track-only-the-first-number/animation/index.html) |
