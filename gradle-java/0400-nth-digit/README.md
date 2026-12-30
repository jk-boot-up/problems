# 400. Nth Digit

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/nth-digit/)

## Problem

Return the `n`-th digit of the sequence `1, 2, 3, …, 9, 10, 11, …` written without gaps.

**Example**
```
3  → 3
11 → 0   (the 0 of 10)
```

**Constraints**
* `1 <= n <= 2^31 - 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-go-through-the-numbers](v1-go-through-the-numbers/README.md) | Go through the numbers | `O(n)` | `O(1)` | [▶ animation](v1-go-through-the-numbers/animation/index.html) |
| [v2-skip-blocks-of-equal-length](v2-skip-blocks-of-equal-length/README.md) | Skip blocks of equal length | `O(log n)` | `O(1)` | [▶ animation](v2-skip-blocks-of-equal-length/animation/index.html) |
