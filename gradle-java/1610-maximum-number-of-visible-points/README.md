# 1610. Maximum Number of Visible Points

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-number-of-visible-points/)

## Problem

You stand at `location` and can turn freely. Your field of view covers `angle` degrees, borders included. Return the largest number of points visible at once. Points at your own location are always visible.

**Example**
```
points = [[2,1],[2,2],[3,3]], angle = 90, location = [1,1] → 3
points = [[1,0],[2,1]], angle = 13, location = [1,1]       → 1
```

**Constraints**
* up to `10^5` points, `0 <= angle < 360`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-start-at-every-point](v1-start-at-every-point/README.md) | Start at every point | `O(n²)` | `O(n)` | [▶ animation](v1-start-at-every-point/animation/index.html) |
| [v2-sort-angles-and-slide-around](v2-sort-angles-and-slide-around/README.md) | Sort angles and slide around | `O(n log n)` | `O(n)` | [▶ animation](v2-sort-angles-and-slide-around/animation/index.html) |
