# 633. Sum of Square Numbers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-square-numbers/)

## Problem

Return whether there are integers `a` and `b` with `a² + b² = c`.

**Example**
```
5 → true   (1 + 4)
3 → false
```

**Constraints**
* `0 <= c <= 2^31 - 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-check-the-prime-factors](v1-check-the-prime-factors/README.md) | Check the prime factors | `O(√c)` | `O(1)` | [▶ animation](v1-check-the-prime-factors/animation/index.html) |
| [v2-close-in-from-both-sides](v2-close-in-from-both-sides/README.md) | Close in from both sides | `O(√c)` | `O(1)` | [▶ animation](v2-close-in-from-both-sides/animation/index.html) |
