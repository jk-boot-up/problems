# 877. Stone Game

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/stone-game/)

## Problem

An even number of piles stands in a row, with an odd total of stones. Alice and Bob take turns, Alice first; each takes the whole first or last pile. Whoever has more stones wins. Return whether Alice wins if both play as well as possible.

**Example**
```
[5,3,4,5] → true
[3,7,2,3] → true
```

**Constraints**
* `2 <= piles.length <= 500`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-best-difference-per-interval](v1-best-difference-per-interval/README.md) | Best difference per interval | `O(n²)` | `O(n²)` | [▶ animation](v1-best-difference-per-interval/animation/index.html) |
| [v2-the-first-player-chooses-the-color](v2-the-first-player-chooses-the-color/README.md) | The first player chooses the color | `O(1)` | `O(1)` | [▶ animation](v2-the-first-player-chooses-the-color/animation/index.html) |
