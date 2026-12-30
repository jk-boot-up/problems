# 546. Remove Boxes

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-boxes/)

## Problem

In each round remove `k >= 1` neighbouring boxes of one colour for `k * k` points. Return the maximum total for removing all boxes.

**Example**
```
[1,3,2,2,2,3,4,3,1] → 23
[1,1,1]             → 9
```

**Constraints**
* `1 <= boxes.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-removal](v1-try-every-removal/README.md) | Try every removal | `O(n!)` | `O(n²)` | [▶ animation](v1-try-every-removal/animation/index.html) |
| [v2-interval-dp-with-a-carried-group](v2-interval-dp-with-a-carried-group/README.md) | Interval DP with a carried group | `O(n⁴)` | `O(n³)` | [▶ animation](v2-interval-dp-with-a-carried-group/animation/index.html) |
