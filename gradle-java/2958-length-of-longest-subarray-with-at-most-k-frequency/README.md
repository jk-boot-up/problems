# 2958. Length of Longest Subarray With at Most K Frequency

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/length-of-longest-subarray-with-at-most-k-frequency/)

## Problem

A subarray is good if no number occurs in it more than `k` times. Return the length of the longest good subarray.

**Example**
```
[1,2,3,1,2,3,1,2], k = 2 → 6
[1,2,1,2,1,2,1,2], k = 1 → 2
[5,5,5,5,5,5,5], k = 4   → 4
```

**Constraints**
* up to `10^5` numbers up to `10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-extend-from-each-start](v1-extend-from-each-start/README.md) | Extend from each start | `O(n²)` | `O(n)` | [▶ animation](v1-extend-from-each-start/animation/index.html) |
| [v2-shrink-until-the-count-fits](v2-shrink-until-the-count-fits/README.md) | Shrink until the count fits | `O(n)` | `O(n)` | [▶ animation](v2-shrink-until-the-count-fits/animation/index.html) |
