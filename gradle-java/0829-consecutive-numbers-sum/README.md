# 829. Consecutive Numbers Sum

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/consecutive-numbers-sum/)

## Problem

Return in how many ways `n` can be written as a sum of consecutive positive integers (a single number counts as well).

**Example**
```
5  → 2   (5, 2 + 3)
9  → 3   (9, 4 + 5, 2 + 3 + 4)
15 → 4
```

**Constraints**
* `1 <= n <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-length](v1-try-every-length/README.md) | Try every length | `O(√n)` | `O(1)` | [▶ animation](v1-try-every-length/animation/index.html) |
| [v2-count-odd-divisors](v2-count-odd-divisors/README.md) | Count odd divisors | `O(√n)` | `O(1)` | [▶ animation](v2-count-odd-divisors/animation/index.html) |
