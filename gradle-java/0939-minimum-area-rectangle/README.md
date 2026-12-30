# 939. Minimum Area Rectangle

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-area-rectangle/)

## Problem

Return the smallest area of a rectangle with sides parallel to the axes whose four corners are in `points`, or 0 if there is none.

**Example**
```
[[1,1],[1,3],[3,1],[3,3],[2,2]]       → 4
[[1,1],[1,3],[3,1],[3,3],[4,1],[4,3]] → 2
```

**Constraints**
* up to `500` points, `0 <= x, y <= 4 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-column-by-column](v1-column-by-column/README.md) | Column by column | `O(n²)` | `O(n²)` | [▶ animation](v1-column-by-column/animation/index.html) |
| [v2-two-points-as-a-diagonal](v2-two-points-as-a-diagonal/README.md) | Two points as a diagonal | `O(n²)` | `O(n)` | [▶ animation](v2-two-points-as-a-diagonal/animation/index.html) |
