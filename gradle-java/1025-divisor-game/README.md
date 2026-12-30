# 1025. Divisor Game

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/divisor-game/)

## Problem

A number `n` is on the board. The player whose turn it is chooses `x` with `0 < x < n` that divides `n` and replaces `n` by `n - x`. Whoever cannot move loses. Alice begins; both play perfectly. Return whether she wins.

**Example**
```
2 → true
3 → false
```

**Constraints**
* `1 <= n <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-table-of-winning-numbers](v1-table-of-winning-numbers/README.md) | Table of winning numbers | `O(n²)` | `O(n)` | [▶ animation](v1-table-of-winning-numbers/animation/index.html) |
| [v2-even-numbers-win](v2-even-numbers-win/README.md) | Even numbers win | `O(1)` | `O(1)` | [▶ animation](v2-even-numbers-win/animation/index.html) |
