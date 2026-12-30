# 464. Can I Win

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/can-i-win/)

## Problem

Two players take turns choosing a number from `1` to `maxChoosableInteger`; each number can be used only once. Whoever first brings the sum to `desiredTotal` or more wins. Return whether the first player can force a win.

**Example**
```
10, 11 → false
10, 0  → true
10, 1  → true
```

**Constraints**
* `1 <= maxChoosableInteger <= 20`, `0 <= desiredTotal <= 300`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-plain-game-search](v1-plain-game-search/README.md) | Plain game search | `O(n!)` | `O(n)` | [▶ animation](v1-plain-game-search/animation/index.html) |
| [v2-memory-per-set-of-used-numbers](v2-memory-per-set-of-used-numbers/README.md) | Memory per set of used numbers | `O(n · 2^n)` | `O(2^n)` | [▶ animation](v2-memory-per-set-of-used-numbers/animation/index.html) |
