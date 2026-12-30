# 1716. Calculate Money in Leetcode Bank

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/calculate-money-in-leetcode-bank/)

## Problem

On the first Monday, 1 dollar is saved. Each day until Sunday, it is 1 dollar more than the day before; each Monday, 1 dollar more than the last Monday. Return the total after `n` days.

**Example**
```
n = 4  → 10   (1 + 2 + 3 + 4)
n = 10 → 37   (28 + 2 + 3 + 4)
n = 20 → 96
```

**Constraints**
* `1 <= n <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-day-by-day](v1-day-by-day/README.md) | Day by day | `O(n)` | `O(1)` | [▶ animation](v1-day-by-day/animation/index.html) |
| [v2-sums-of-weeks-and-days](v2-sums-of-weeks-and-days/README.md) | Sums of weeks and days | `O(1)` | `O(1)` | [▶ animation](v2-sums-of-weeks-and-days/animation/index.html) |
