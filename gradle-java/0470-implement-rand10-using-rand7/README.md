# 470. Implement Rand10() Using Rand7()

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Randomized &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/implement-rand10-using-rand7/)

## Problem

`rand7()` returns each number from 1 to 7 with equal probability. Build `rand10()` from it, which returns each number from 1 to 10 with equal probability. No other source of randomness is allowed.

**Example**
```
three calls → for example 3, 8, 10
```

**Constraints**
* up to `10^5` calls

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-half-and-fifth-separately](v1-half-and-fifth-separately/README.md) | Half and fifth separately | `O(1)` | `O(1)` | [▶ animation](v1-half-and-fifth-separately/animation/index.html) |
| [v2-two-calls-as-one-of-49](v2-two-calls-as-one-of-49/README.md) | Two calls as one of 49 | `O(1)` | `O(1)` | [▶ animation](v2-two-calls-as-one-of-49/animation/index.html) |
