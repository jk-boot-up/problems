# 679. 24 Game

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/24-game/)

## Problem

Four cards show numbers from 1 to 9. Return whether `+ - * /` and parentheses can combine all four to 24. Division is exact (not integer division); signs cannot be used as a unary minus, and digits cannot be joined.

**Example**
```
[4,1,8,7] → true   ((8 − 4) × (7 − 1))
[1,2,1,2] → false
```

**Constraints**
* exactly four cards

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sets-of-values-for-each-subset](v1-sets-of-values-for-each-subset/README.md) | Sets of values for each subset | `O(1)` | `O(1)` | [▶ animation](v1-sets-of-values-for-each-subset/animation/index.html) |
| [v2-combine-two-numbers-at-a-time](v2-combine-two-numbers-at-a-time/README.md) | Combine two numbers at a time | `O(1)` | `O(1)` | [▶ animation](v2-combine-two-numbers-at-a-time/animation/index.html) |
