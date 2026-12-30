# 2956. Find Common Elements Between Two Arrays

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-common-elements-between-two-arrays/)

## Problem

Return `[a, b]`: `a` is the number of indices in `nums1` whose value occurs in `nums2`, `b` the number of indices in `nums2` whose value occurs in `nums1`.

**Example**
```
[2,3,2], [1,2]             → [2,1]
[4,3,2,3,1], [2,2,5,2,3,6] → [3,4]
[3,4,2,3], [1,5]           → [0,0]
```

**Constraints**
* lengths and values from 1 to 100

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-in-the-other-array](v1-search-in-the-other-array/README.md) | Search in the other array | `O(n · m)` | `O(1)` | [▶ animation](v1-search-in-the-other-array/animation/index.html) |
| [v2-mark-the-values](v2-mark-the-values/README.md) | Mark the values | `O(n + m)` | `O(1)` | [▶ animation](v2-mark-the-values/animation/index.html) |
