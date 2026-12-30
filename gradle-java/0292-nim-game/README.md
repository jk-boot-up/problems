# 292. Nim Game

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/nim-game/)

## Problem

There is a heap of `n` stones. Players alternate removing 1, 2 or 3 stones; whoever takes the last stone wins. You move first and both
players play optimally. Return `true` if you can win.

**Example**
```
n = 4 → false
n = 1 → true
n = 5 → true
```

**Constraints**
* `1 <= n <= 2^31 - 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-winning-positions-step-by-step](v1-winning-positions-step-by-step/README.md) | Winning positions step by step | `O(n)` | `O(1)` | [▶ animation](v1-winning-positions-step-by-step/animation/index.html) |
| [v2-multiples-of-four-lose](v2-multiples-of-four-lose/README.md) | Multiples of four lose | `O(1)` | `O(1)` | [▶ animation](v2-multiples-of-four-lose/animation/index.html) |
