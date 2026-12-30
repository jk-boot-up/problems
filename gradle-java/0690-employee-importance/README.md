# 690. Employee Importance

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/employee-importance/)

## Problem

Every employee has an `id`, an `importance` and the ids of the direct subordinates. Return the total importance of the employee `id` and all direct and indirect subordinates.

**Example**
```
[[1,5,[2,3]],[2,3,[]],[3,3,[]]], id = 1 → 11
[[1,2,[5]],[5,-3,[]]], id = 5           → -3
```

**Constraints**
* up to `2000` employees; the ids are unique

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-the-list-every-time](v1-search-the-list-every-time/README.md) | Search the list every time | `O(n²)` | `O(n)` | [▶ animation](v1-search-the-list-every-time/animation/index.html) |
| [v2-map-and-queue](v2-map-and-queue/README.md) | Map and queue | `O(n)` | `O(n)` | [▶ animation](v2-map-and-queue/animation/index.html) |
