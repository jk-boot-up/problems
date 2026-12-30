# 349. Intersection of Two Arrays

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/intersection-of-two-arrays/)

## Problem

Return the distinct values present in both `nums1` and `nums2`, in any order.

**Example**
```
[1,2,2,1], [2,2] → [2],   [4,9,5], [9,4,9,8,4] → [9,4]
```

**Constraints**
* `1 <= length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-everything](v1-compare-everything/README.md) | Compare everything | `O(m · n)` | `O(1)` | [▶ animation](v1-compare-everything/animation/index.html) |
| [v2-sort-and-walk-together](v2-sort-and-walk-together/README.md) | Sort and walk together | `O(m log m + n log n)` | `O(m + n)` | [▶ animation](v2-sort-and-walk-together/animation/index.html) |
| [v3-hash-sets](v3-hash-sets/README.md) | Hash sets | `O(m + n)` | `O(m)` | [▶ animation](v3-hash-sets/animation/index.html) |
