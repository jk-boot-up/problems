# 749. Contain Virus

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/contain-virus/)

## Problem

Infected cells (1) spread every night to all neighbouring healthy cells (0) unless a wall is in between. Each day, one region can be surrounded completely with walls: the one that would infect the most healthy cells next. Return the number of walls used until the virus is contained or everything is infected.

**Example**
```
[[0,1,0,0,0,0,0,1],[0,1,0,0,0,0,0,1],[0,0,0,0,0,0,0,1],[0,0,0,0,0,0,0,0]] → 10
[[1,1,1],[1,0,1],[1,1,1]]                                                 → 4
```

**Constraints**
* up to `50 × 50` cells; the region to choose is always unique

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-regions-as-sets-of-a-union-find](v1-regions-as-sets-of-a-union-find/README.md) | Regions as sets of a union-find | `O(d · m · n)` | `O(m · n)` | [▶ animation](v1-regions-as-sets-of-a-union-find/animation/index.html) |
| [v2-simulate-day-by-day](v2-simulate-day-by-day/README.md) | Simulate day by day | `O(d · m · n)` | `O(m · n)` | [▶ animation](v2-simulate-day-by-day/animation/index.html) |
