# 657. Robot Return to Origin

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Simulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/robot-return-to-origin/)

## Problem

A robot starts at (0, 0) and moves by `U`, `D`, `L`, `R`. Return whether it ends at (0, 0).

**Example**
```
"UD" → true
"LL" → false
```

**Constraints**
* `1 <= moves.length <= 2 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-letter-counts](v1-compare-letter-counts/README.md) | Compare letter counts | `O(n)` | `O(1)` | [▶ animation](v1-compare-letter-counts/animation/index.html) |
| [v2-follow-the-position](v2-follow-the-position/README.md) | Follow the position | `O(n)` | `O(1)` | [▶ animation](v2-follow-the-position/animation/index.html) |
