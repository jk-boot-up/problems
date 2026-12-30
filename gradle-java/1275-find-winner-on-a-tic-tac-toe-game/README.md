# 1275. Find Winner on a Tic Tac Toe Game

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-winner-on-a-tic-tac-toe-game/)

## Problem

`moves` lists the moves of a tic-tac-toe game, starting with A. Return `"A"` or `"B"` if that player has won, `"Draw"` if the board is full, and `"Pending"` otherwise.

**Example**
```
[[0,0],[2,0],[1,1],[2,1],[2,2]]       → "A"
[[0,0],[1,1],[0,1],[0,2],[1,0],[2,0]] → "B"
```

**Constraints**
* `1 <= moves.length <= 9`, moves are valid

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-play-and-check-all-lines](v1-play-and-check-all-lines/README.md) | Play and check all lines | `O(m)` | `O(1)` | [▶ animation](v1-play-and-check-all-lines/animation/index.html) |
| [v2-count-marks-per-line](v2-count-marks-per-line/README.md) | Count marks per line | `O(m)` | `O(1)` | [▶ animation](v2-count-marks-per-line/animation/index.html) |
