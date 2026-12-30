# 365. Water and Jug Problem

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/water-and-jug-problem/)

## Problem

There are two jugs with `x` and `y` litres and unlimited water. You may fill a jug, empty it, or pour one into the other until it is full or the first is empty. Return whether both jugs together can hold exactly `target` litres.

**Example**
```
x = 3, y = 5, target = 4 → true
x = 2, y = 6, target = 5 → false
x = 1, y = 2, target = 3 → true
```

**Constraints**
* `1 <= x, y, target <= 10^3`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-all-states](v1-search-all-states/README.md) | Search all states | `O(x · y)` | `O(x · y)` | [▶ animation](v1-search-all-states/animation/index.html) |
| [v2-greatest-common-divisor](v2-greatest-common-divisor/README.md) | Greatest common divisor | `O(log(x + y))` | `O(1)` | [▶ animation](v2-greatest-common-divisor/animation/index.html) |
