# 2866. Beautiful Towers II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/beautiful-towers-ii/)

## Problem

Build `n` towers with heights between 1 and `maxHeights[i]`. They must form a mountain: never falling up to a peak, never rising after it. Return the largest possible sum of heights.

**Example**
```
[5,3,4,1,1]   → 13   (5,3,3,1,1)
[6,5,3,9,2,7] → 22   (3,3,3,9,2,2)
[3,2,5,5,2,3] → 18   (2,2,5,5,2,2)
```

**Constraints**
* up to `10^5` towers, heights up to `10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-peak](v1-try-every-peak/README.md) | Try every peak | `O(n²)` | `O(1)` | [▶ animation](v1-try-every-peak/animation/index.html) |
| [v2-best-slope-from-both-sides](v2-best-slope-from-both-sides/README.md) | Best slope from both sides | `O(n)` | `O(n)` | [▶ animation](v2-best-slope-from-both-sides/animation/index.html) |
