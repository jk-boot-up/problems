# 2833. Furthest Point From Origin

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/furthest-point-from-origin/)

## Problem

Each move goes one step left (`L`) or right (`R`) on the number line, starting at 0. For a blank `_`, you choose the direction. Return the largest possible distance from 0 after all moves.

**Example**
```
"L_RL__R" → 3
"_R__LL_" → 5
"_______" → 7
```

**Constraints**
* up to `50` moves

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-walk-twice](v1-walk-twice/README.md) | Walk twice | `O(n)` | `O(1)` | [▶ animation](v1-walk-twice/animation/index.html) |
| [v2-blanks-strengthen-the-larger-side](v2-blanks-strengthen-the-larger-side/README.md) | Blanks strengthen the larger side | `O(n)` | `O(1)` | [▶ animation](v2-blanks-strengthen-the-larger-side/animation/index.html) |
