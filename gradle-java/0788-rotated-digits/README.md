# 788. Rotated Digits

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rotated-digits/)

## Problem

Rotating by 180° keeps 0, 1, 8, swaps 2 with 5 and 6 with 9, and makes 3, 4, 7 invalid. A number is good if all its digits stay valid and the number changes. Return how many numbers from 1 to `n` are good.

**Example**
```
10 → 4   (2, 5, 6, 9)
1  → 0
2  → 1
```

**Constraints**
* `1 <= n <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-check-every-number](v1-check-every-number/README.md) | Check every number | `O(n log n)` | `O(1)` | [▶ animation](v1-check-every-number/animation/index.html) |
| [v2-reuse-the-result-without-the-last-digit](v2-reuse-the-result-without-the-last-digit/README.md) | Reuse the result without the last digit | `O(n)` | `O(n)` | [▶ animation](v2-reuse-the-result-without-the-last-digit/animation/index.html) |
