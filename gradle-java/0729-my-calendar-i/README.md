# 729. My Calendar I

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/my-calendar-i/)

## Problem

`book(start, end)` adds the half-open event `[start, end)` and returns true if it overlaps with no earlier booking; otherwise it returns false and adds nothing.

**Example**
```
book(10, 20) → true, book(15, 25) → false, book(20, 30) → true
```

**Constraints**
* `0 <= start < end <= 10^9`, up to `1000` calls

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-check-all-bookings](v1-check-all-bookings/README.md) | Check all bookings | `O(n)` | `O(n)` | [▶ animation](v1-check-all-bookings/animation/index.html) |
| [v2-neighbours-in-a-sorted-map](v2-neighbours-in-a-sorted-map/README.md) | Neighbours in a sorted map | `O(log n)` | `O(n)` | [▶ animation](v2-neighbours-in-a-sorted-map/animation/index.html) |
