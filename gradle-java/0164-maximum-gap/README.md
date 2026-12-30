# 164. Maximum Gap

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-gap/)

## Problem

Return the largest difference between two neighbours in the sorted order of `nums`, or 0 for fewer than two elements. Linear time and space are required.

**Example**
```
[3,6,9,1] → 3
[10]      → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `0 <= nums[i] <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-with-the-library](v1-sort-with-the-library/README.md) | Sort with the library | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-with-the-library/animation/index.html) |
| [v2-radix-sort](v2-radix-sort/README.md) | Radix sort | `O(n)` | `O(n)` | [▶ animation](v2-radix-sort/animation/index.html) |
| [v3-buckets-smaller-than-the-gap](v3-buckets-smaller-than-the-gap/README.md) | Buckets smaller than the gap | `O(n)` | `O(n)` | [▶ animation](v3-buckets-smaller-than-the-gap/animation/index.html) |
