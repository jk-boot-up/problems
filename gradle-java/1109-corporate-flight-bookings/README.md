# 1109. Corporate Flight Bookings

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/corporate-flight-bookings/)

## Problem

`bookings[i] = [first, last, seats]` reserves `seats` seats on each of the flights `first` to `last`. Return the total for each of the `n` flights.

**Example**
```
[[1,2,10],[2,3,20],[2,5,25]], n = 5 → [10,55,45,25,25]
[[1,2,10],[2,2,15]], n = 2          → [10,25]
```

**Constraints**
* up to `2 * 10^4` flights and bookings

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-add-to-every-flight](v1-add-to-every-flight/README.md) | Add to every flight | `O(n · b)` | `O(1)` | [▶ animation](v1-add-to-every-flight/animation/index.html) |
| [v2-record-only-the-changes](v2-record-only-the-changes/README.md) | Record only the changes | `O(n + b)` | `O(1)` | [▶ animation](v2-record-only-the-changes/animation/index.html) |
