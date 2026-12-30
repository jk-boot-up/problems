# 2591. Distribute Money to Maximum Children

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/distribute-money-to-maximum-children/)

## Problem

Distribute all the money so that every child gets at least 1 dollar and nobody gets exactly 4. Return the largest possible number of children with exactly 8 dollars, or -1 if it is impossible.

**Example**
```
money = 20, children = 3 → 1   (8, 9, 3)
money = 16, children = 2 → 2
```

**Constraints**
* `1 <= money <= 200`, `2 <= children <= 30`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-number-of-eights](v1-try-every-number-of-eights/README.md) | Try every number of eights | `O(c)` | `O(1)` | [▶ animation](v1-try-every-number-of-eights/animation/index.html) |
| [v2-give-one-dollar-then-sevens](v2-give-one-dollar-then-sevens/README.md) | Give one dollar, then sevens | `O(1)` | `O(1)` | [▶ animation](v2-give-one-dollar-then-sevens/animation/index.html) |
