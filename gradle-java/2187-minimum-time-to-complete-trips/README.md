# 2187. Minimum Time to Complete Trips

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-time-to-complete-trips/)

## Problem

Bus `i` needs `time[i]` per trip and drives without pause; all buses drive independently. Return the shortest time in which they complete at least `totalTrips` trips together.

**Example**
```
time = [1,2,3], totalTrips = 5 → 3
time = [2], totalTrips = 1     → 2
```

**Constraints**
* `1 <= time.length <= 10^5`, `1 <= time[i], totalTrips <= 10^7`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-next-finished-trip-from-a-heap](v1-next-finished-trip-from-a-heap/README.md) | Next finished trip from a heap | `O(k log n)` | `O(n)` | [▶ animation](v1-next-finished-trip-from-a-heap/animation/index.html) |
| [v2-search-the-time](v2-search-the-time/README.md) | Search the time | `O(n log(min · total))` | `O(1)` | [▶ animation](v2-search-the-time/animation/index.html) |
