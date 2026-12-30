# 2215. Find the Difference of Two Arrays

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-difference-of-two-arrays/)

## Problem

Return `[a, b]` where `a` holds the distinct values of `nums1` not in `nums2`, and `b` the distinct values of `nums2` not in `nums1`
(any order).

**Example**
```
nums1 = [1,2,3], nums2 = [2,4,6] → [[1,3],[4,6]]
```

**Constraints**
* `1 <= nums1.length, nums2.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-in-the-other-array](v1-search-in-the-other-array/README.md) | Search in the other array | `O(m · n + m² + n²)` | `O(m + n)` | [▶ animation](v1-search-in-the-other-array/animation/index.html) |
| [v2-two-hash-sets](v2-two-hash-sets/README.md) | Two hash sets | `O(m + n)` | `O(m + n)` | [▶ animation](v2-two-hash-sets/animation/index.html) |
