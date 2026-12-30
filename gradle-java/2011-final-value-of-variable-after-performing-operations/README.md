# 2011. Final Value of Variable After Performing Operations

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Simulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/final-value-of-variable-after-performing-operations/)

## Problem

The operations `++X` and `X++` increase X by 1, `--X` and `X--` decrease it by 1. X begins with 0. Return the final value.

**Example**
```
["--X","X++","X++"]       → 1
["X++","++X","--X","X--"] → 0
```

**Constraints**
* up to `100` operations

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-the-texts](v1-compare-the-texts/README.md) | Compare the texts | `O(n)` | `O(1)` | [▶ animation](v1-compare-the-texts/animation/index.html) |
| [v2-look-at-the-middle-character](v2-look-at-the-middle-character/README.md) | Look at the middle character | `O(n)` | `O(1)` | [▶ animation](v2-look-at-the-middle-character/animation/index.html) |
