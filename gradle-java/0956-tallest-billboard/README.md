# 956. Tallest Billboard

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/tallest-billboard/)

## Problem

Weld rods together to two supports of equal height; not all rods must be used. Return the largest possible height, or 0.

**Example**
```
[1,2,3,6]     → 6
[1,2,3,4,5,6] → 10
[1,2]         → 0
```

**Constraints**
* up to `20` rods with a total length of at most `5000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-three-choices-per-rod](v1-three-choices-per-rod/README.md) | Three choices per rod | `O(3^n)` | `O(n)` | [▶ animation](v1-three-choices-per-rod/animation/index.html) |
| [v2-best-height-for-each-difference](v2-best-height-for-each-difference/README.md) | Best height for each difference | `O(n · S)` | `O(S)` | [▶ animation](v2-best-height-for-each-difference/animation/index.html) |
