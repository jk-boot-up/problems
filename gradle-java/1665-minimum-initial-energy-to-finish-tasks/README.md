# 1665. Minimum Initial Energy to Finish Tasks

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-initial-energy-to-finish-tasks/)

## Problem

Task `[actual, minimum]` can only be started with at least `minimum` energy and uses `actual` of it. In a freely chosen order, return the smallest initial energy that allows all tasks.

**Example**
```
[[1,2],[2,4],[4,8]]                   → 8
[[1,3],[2,4],[10,11],[10,12],[8,9]]   → 32
```

**Constraints**
* `1 <= tasks.length <= 10^5`, `actual <= minimum <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-backwards-from-the-last-task](v1-backwards-from-the-last-task/README.md) | Backwards from the last task | `O(n log n)` | `O(1)` | [▶ animation](v1-backwards-from-the-last-task/animation/index.html) |
| [v2-largest-reserve-first](v2-largest-reserve-first/README.md) | Largest reserve first | `O(n log n)` | `O(1)` | [▶ animation](v2-largest-reserve-first/animation/index.html) |
