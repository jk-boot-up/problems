# 757. Set Intersection Size At Least Two

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Intervals &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/set-intersection-size-at-least-two/)

## Problem

Return the smallest size of a set of integers that contains at least two numbers from each interval `[start, end]`.

**Example**
```
[[1,3],[3,7],[8,9]]       → 5
[[1,3],[1,4],[2,5],[3,5]] → 3
[[1,2],[2,3],[2,4],[4,5]] → 5
```

**Constraints**
* up to `3000` intervals

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-go-backwards-by-start](v1-go-backwards-by-start/README.md) | Go backwards by start | `O(n²)` | `O(n)` | [▶ animation](v1-go-backwards-by-start/animation/index.html) |
| [v2-remember-the-two-largest-points](v2-remember-the-two-largest-points/README.md) | Remember the two largest points | `O(n log n)` | `O(n)` | [▶ animation](v2-remember-the-two-largest-points/animation/index.html) |
