# 419. Battleships in a Board

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/battleships-in-a-board/)

## Problem

A board of `'X'` (ship) and `'.'` (water) holds straight horizontal or vertical ships, never touching each other. Count the ships in one
pass, using O(1) extra memory and without modifying the board.

**Example**
```
X . . X
. . . X    → 2
. . . X
```

**Constraints**
* `1 <= m, n <= 200`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sink-each-ship](v1-sink-each-ship/README.md) | Sink each ship | `O(m · n)` | `O(m · n)` | [▶ animation](v1-sink-each-ship/animation/index.html) |
| [v2-count-ship-heads](v2-count-ship-heads/README.md) | Count ship heads | `O(mn)` | `O(1)` | [▶ animation](v2-count-ship-heads/animation/index.html) |
