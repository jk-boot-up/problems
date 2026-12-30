# 2419. Longest Subarray With Maximum Bitwise AND

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-subarray-with-maximum-bitwise-and/)

## Problem

Look at the subarrays whose bitwise AND is as large as possible. Return the length of the longest one.

**Example**
```
[1,2,3,3,2,2] → 2
[1,2,3,4]     → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-and-of-all-subarrays](v1-and-of-all-subarrays/README.md) | AND of all subarrays | `O(n²)` | `O(1)` | [▶ animation](v1-and-of-all-subarrays/animation/index.html) |
| [v2-longest-run-of-the-maximum](v2-longest-run-of-the-maximum/README.md) | Longest run of the maximum | `O(n)` | `O(1)` | [▶ animation](v2-longest-run-of-the-maximum/animation/index.html) |
