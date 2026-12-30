# 2008. Maximum Earnings From Taxi

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-earnings-from-taxi/)

## Problem

A taxi drives from point 1 to `n` without turning back. Ride `[start, end, tip]` pays `end - start + tip`. Only one passenger at a time is possible, but one may get in where another gets out. Return the largest earnings.

**Example**
```
n = 5, [[2,5,4],[1,5,1]]                                            → 7
n = 20, [[1,6,1],[3,10,2],[10,12,3],[11,12,2],[12,15,2],[13,18,1]] → 20
```

**Constraints**
* `n <= 10^5`, up to `3 * 10^4` rides

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-rides-and-binary-search](v1-sort-rides-and-binary-search/README.md) | Sort rides and binary search | `O(r log r)` | `O(r)` | [▶ animation](v1-sort-rides-and-binary-search/animation/index.html) |
| [v2-dp-over-the-road](v2-dp-over-the-road/README.md) | DP over the road | `O(n + r)` | `O(n + r)` | [▶ animation](v2-dp-over-the-road/animation/index.html) |
