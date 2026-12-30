# 1840. Maximum Building Height

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-building-height/)

## Problem

Buildings `1 … n` stand in a row. Building 1 has height 0, neighbouring heights differ by at most 1, and `restrictions[i] = [id, maxHeight]` limits single buildings. Return the largest possible height of the tallest building.

**Example**
```
n = 5, restrictions = [[2,1],[4,1]]                 → 2
n = 6, restrictions = []                            → 5
n = 10, restrictions = [[5,3],[2,5],[7,4],[10,3]]   → 5
```

**Constraints**
* `2 <= n <= 10^9`, up to `10^5` restrictions

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-all-limits-with-each-other](v1-compare-all-limits-with-each-other/README.md) | Compare all limits with each other | `O(r²)` | `O(r)` | [▶ animation](v1-compare-all-limits-with-each-other/animation/index.html) |
| [v2-two-passes-over-the-limits](v2-two-passes-over-the-limits/README.md) | Two passes over the limits | `O(r log r)` | `O(r)` | [▶ animation](v2-two-passes-over-the-limits/animation/index.html) |
