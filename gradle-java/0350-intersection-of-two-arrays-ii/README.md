# 350. Intersection of Two Arrays II

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/intersection-of-two-arrays-ii/)

## Problem

Return the intersection of `nums1` and `nums2`, where each value appears as many times as it shows in **both** arrays, in any order.

**Example**
```
[1,2,2,1], [2,2] → [2,2],   [4,9,5], [9,4,9,8,4] → [4,9]
```

**Constraints**
* `1 <= length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-strike-out-matches](v1-strike-out-matches/README.md) | Strike out matches | `O(m · n)` | `O(n)` | [▶ animation](v1-strike-out-matches/animation/index.html) |
| [v2-sort-and-walk-together](v2-sort-and-walk-together/README.md) | Sort and walk together | `O(m log m + n log n)` | `O(m + n)` | [▶ animation](v2-sort-and-walk-together/animation/index.html) |
| [v3-hash-map-counts](v3-hash-map-counts/README.md) | Hash map counts | `O(m + n)` | `O(m)` | [▶ animation](v3-hash-map-counts/animation/index.html) |
