# 754. Reach a Number

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reach-a-number/)

## Problem

You start at 0. Move number `i` goes `i` steps to the left or to the right. Return the fewest moves to land exactly on `target`.

**Example**
```
2 → 3   (1 − 2 + 3)
3 → 2   (1 + 2)
```

**Constraints**
* `-10^9 <= target <= 10^9`, `target != 0`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-add-moves-one-by-one](v1-add-moves-one-by-one/README.md) | Add moves one by one | `O(√t)` | `O(1)` | [▶ animation](v1-add-moves-one-by-one/animation/index.html) |
| [v2-parity-of-the-overshoot](v2-parity-of-the-overshoot/README.md) | Parity of the overshoot | `O(1)` | `O(1)` | [▶ animation](v2-parity-of-the-overshoot/animation/index.html) |
