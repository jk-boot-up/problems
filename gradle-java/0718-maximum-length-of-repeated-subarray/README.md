# 718. Maximum Length of Repeated Subarray

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-length-of-repeated-subarray/)

## Problem

Return the largest length of a subarray that occurs in both `nums1` and `nums2`.

**Example**
```
[1,2,3,2,1], [3,2,1,4,7] → 3   ([3,2,1])
[0,0,0,0,0], [0,0,0,0,0] → 5
```

**Constraints**
* `1 <= lengths <= 1000`, `0 <= values <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-dp-over-end-positions](v1-dp-over-end-positions/README.md) | DP over end positions | `O(m · n)` | `O(n)` | [▶ animation](v1-dp-over-end-positions/animation/index.html) |
| [v2-binary-search-with-rolling-hash](v2-binary-search-with-rolling-hash/README.md) | Binary search with rolling hash | `O((m + n) log min(m, n))` | `O(m)` | [▶ animation](v2-binary-search-with-rolling-hash/animation/index.html) |
