# 1436. Destination City

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/destination-city/)

## Problem

Each entry `[a, b]` is a direct path from city `a` to city `b`; together they form one line without a loop. Return the city where the line ends.

**Example**
```
[["London","New York"],["New York","Lima"],["Lima","Sao Paulo"]] → "Sao Paulo"
```

**Constraints**
* up to `100` paths

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-follow-the-paths](v1-follow-the-paths/README.md) | Follow the paths | `O(n²)` | `O(1)` | [▶ animation](v1-follow-the-paths/animation/index.html) |
| [v2-set-of-start-cities](v2-set-of-start-cities/README.md) | Set of start cities | `O(n)` | `O(n)` | [▶ animation](v2-set-of-start-cities/animation/index.html) |
