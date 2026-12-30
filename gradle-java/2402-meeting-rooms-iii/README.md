# 2402. Meeting Rooms III

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/meeting-rooms-iii/)

## Problem

There are `n` rooms. Meetings `[start, end)` are served in order of start: each takes the lowest-numbered free room, or, if all are busy, waits for the first room to become free
and keeps its duration. Return the room that hosted the most meetings (lowest number on ties).

**Example**
```
n = 2, [[0,10],[1,5],[2,7],[3,4]]         → 0
n = 3, [[1,20],[2,10],[3,5],[4,9],[6,8]]  → 1
```

**Constraints**
* `1 <= n <= 100`, up to `10^5` meetings, start times are distinct

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-scan-the-rooms](v1-scan-the-rooms/README.md) | Scan the rooms | `O(m log m + m · n)` | `O(n + m)` | [▶ animation](v1-scan-the-rooms/animation/index.html) |
| [v2-two-heaps-free-and-busy-rooms](v2-two-heaps-free-and-busy-rooms/README.md) | Two heaps: free and busy rooms | `O(m log m + m log n)` | `O(n + m)` | [▶ animation](v2-two-heaps-free-and-busy-rooms/animation/index.html) |
