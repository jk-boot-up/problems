# 1679. Max Number of K-Sum Pairs

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-number-of-k-sum-pairs/)

## Problem

In one operation, remove two numbers whose sum is `k`. Return the maximum number of operations.

**Example**
```
nums = [1,2,3,4], k = 5   → 2
nums = [3,1,3,4,3], k = 6 → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-a-partner-each-time](v1-search-a-partner-each-time/README.md) | Search a partner each time | `O(n²)` | `O(n)` | [▶ animation](v1-search-a-partner-each-time/animation/index.html) |
| [v2-sort-and-close-in](v2-sort-and-close-in/README.md) | Sort and close in | `O(n log n)` | `O(1)` | [▶ animation](v2-sort-and-close-in/animation/index.html) |
| [v3-hash-map-of-waiting-numbers](v3-hash-map-of-waiting-numbers/README.md) | Hash map of waiting numbers | `O(n)` | `O(n)` | [▶ animation](v3-hash-map-of-waiting-numbers/animation/index.html) |
