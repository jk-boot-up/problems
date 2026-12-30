# 871. Minimum Number of Refueling Stops

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-refueling-stops/)

## Problem

A car starts with `startFuel` litres and uses one per mile. Station `[position, fuel]` lies on the way; a stop takes all its fuel. Return the fewest stops needed to reach `target` miles, or -1.

**Example**
```
target = 100, startFuel = 10, [[10,60],[20,30],[30,30],[60,40]] → 2
target = 100, startFuel = 1,  [[10,100]]                        → -1
target = 1,   startFuel = 1,  []                                → 0
```

**Constraints**
* up to 500 stations, sorted by position

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-dp-over-the-number-of-stops](v1-dp-over-the-number-of-stops/README.md) | DP over the number of stops | `O(n²)` | `O(n)` | [▶ animation](v1-dp-over-the-number-of-stops/animation/index.html) |
| [v2-refuel-in-hindsight](v2-refuel-in-hindsight/README.md) | Refuel in hindsight | `O(n log n)` | `O(n)` | [▶ animation](v2-refuel-in-hindsight/animation/index.html) |
