# 488. Zuma Game

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/zuma-game/)

## Problem

Insert balls from `hand` anywhere into the row `board`. Groups of three or more equal neighbours vanish, and this can go on in a chain. Return the fewest balls needed to clear the board, or -1.

**Example**
```
board = "WRRBBW", hand = "RB"      → -1
board = "WWRRBBWW", hand = "WRBRW" → 2
board = "G", hand = "GGGGG"        → 2
```

**Constraints**
* up to `16` balls on the board and `5` in the hand

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-depth-first-over-all-insertions](v1-depth-first-over-all-insertions/README.md) | Depth-first over all insertions | `O((n + h)^h · n)` | `O(number of states)` | [▶ animation](v1-depth-first-over-all-insertions/animation/index.html) |
| [v2-breadth-first-search-with-pruning](v2-breadth-first-search-with-pruning/README.md) | Breadth-first search with pruning | `O((n + h)^h · n)` | `O(number of states)` | [▶ animation](v2-breadth-first-search-with-pruning/animation/index.html) |
