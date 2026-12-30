# 1488. Avoid Flood in The City

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/avoid-flood-in-the-city/)

## Problem

`rains[i] > 0`: it rains on this lake, which becomes full; a full lake must not get rain again. `rains[i] == 0`: choose one lake to dry. Return an array with -1 for rainy days and the chosen lake for dry days, or an empty array if a flood cannot be avoided. Any valid answer is fine.

**Example**
```
[1,2,3,4]     → [-1,-1,-1,-1]
[1,2,0,0,2,1] → [-1,-1,2,1,-1,-1]
[1,2,0,1,2]   → []
```

**Constraints**
* `1 <= rains.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-scan-for-a-dry-day](v1-scan-for-a-dry-day/README.md) | Scan for a dry day | `O(n²)` | `O(n)` | [▶ animation](v1-scan-for-a-dry-day/animation/index.html) |
| [v2-sorted-set-of-dry-days](v2-sorted-set-of-dry-days/README.md) | Sorted set of dry days | `O(n log n)` | `O(n)` | [▶ animation](v2-sorted-set-of-dry-days/animation/index.html) |
