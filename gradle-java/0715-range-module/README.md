# 715. Range Module

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/range-module/)

## Problem

Track half-open ranges of numbers: `addRange(l, r)` tracks `[l, r)`, `removeRange(l, r)` stops tracking it, and `queryRange(l, r)` returns whether every number in `[l, r)` is tracked.

**Example**
```
addRange(10, 20), removeRange(14, 16)
queryRange(10, 14) → true, queryRange(13, 15) → false, queryRange(16, 17) → true
```

**Constraints**
* `1 <= l < r <= 10^9`, up to `10^4` calls

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-list-of-ranges](v1-list-of-ranges/README.md) | List of ranges | `O(n)` | `O(n)` | [▶ animation](v1-list-of-ranges/animation/index.html) |
| [v2-disjoint-ranges-in-a-sorted-map](v2-disjoint-ranges-in-a-sorted-map/README.md) | Disjoint ranges in a sorted map | `O(k log n)` | `O(n)` | [▶ animation](v2-disjoint-ranges-in-a-sorted-map/animation/index.html) |
