# 475. Heaters

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/heaters/)

## Problem

All heaters share one warming radius. Given the positions of `houses` and `heaters` on a line, return the smallest radius that warms every house.

**Example**
```
houses = [1,2,3],   heaters = [2]    → 1
houses = [1,2,3,4], heaters = [1,4]  → 1
houses = [1,5],     heaters = [2]    → 3
```

**Constraints**
* up to `3 * 10^4` houses and heaters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-check-every-heater-for-every-house](v1-check-every-heater-for-every-house/README.md) | Check every heater for every house | `O(m · n)` | `O(1)` | [▶ animation](v1-check-every-heater-for-every-house/animation/index.html) |
| [v2-binary-search-per-house](v2-binary-search-per-house/README.md) | Binary search per house | `O((m + n) log n)` | `O(1)` | [▶ animation](v2-binary-search-per-house/animation/index.html) |
| [v3-sort-and-move-together](v3-sort-and-move-together/README.md) | Sort and move together | `O(m log m + n log n)` | `O(1)` | [▶ animation](v3-sort-and-move-together/animation/index.html) |
