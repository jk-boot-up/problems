# 2594. Minimum Time to Repair Cars

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-time-to-repair-cars/)

## Problem

A mechanic of rank `r` repairs `n` cars in `r · n²` minutes. All work at the same time. Return the shortest time to repair `cars` cars.

**Example**
```
ranks = [4,2,3,1], cars = 10 → 16
ranks = [5,1,8], cars = 6    → 16
```

**Constraints**
* `1 <= ranks.length <= 10^5`, `1 <= ranks[i] <= 100`, `1 <= cars <= 10^6`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-assign-one-car-after-another](v1-assign-one-car-after-another/README.md) | Assign one car after another | `O(c log m)` | `O(m)` | [▶ animation](v1-assign-one-car-after-another/animation/index.html) |
| [v2-search-the-time](v2-search-the-time/README.md) | Search the time | `O(m log(r · c²))` | `O(1)` | [▶ animation](v2-search-the-time/animation/index.html) |
