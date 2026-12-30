# 3186. Maximum Total Damage With Spell Casting

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-total-damage-with-spell-casting/)

## Problem

If a spell with damage `d` is cast, no spell with damage `d - 2`, `d - 1`, `d + 1` or `d + 2` may be cast; equal ones are allowed. Return the largest total damage.

**Example**
```
[1,1,3,4] → 6   (1 + 1 + 4)
[7,1,6,6] → 13  (1 + 6 + 6)
```

**Constraints**
* `1 <= power.length <= 10^5`, `1 <= power[i] <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sorted-map-with-a-search](v1-sorted-map-with-a-search/README.md) | Sorted map with a search | `O(n log n)` | `O(n)` | [▶ animation](v1-sorted-map-with-a-search/animation/index.html) |
| [v2-sorted-values-with-a-second-pointer](v2-sorted-values-with-a-second-pointer/README.md) | Sorted values with a second pointer | `O(n log n)` | `O(n)` | [▶ animation](v2-sorted-values-with-a-second-pointer/animation/index.html) |
