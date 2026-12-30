# 594. Longest Harmonious Subsequence

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-harmonious-subsequence/)

## Problem

A **harmonious** array has a difference of exactly 1 between its maximum and minimum. Return the length of the longest harmonious
subsequence of `nums`.

**Example**
```
[1,3,2,2,5,2,3,7] → 5 ([3,2,2,2,3]),   [1,2,3,4] → 2,   [1,1,1,1] → 0
```

**Constraints**
* `1 <= nums.length <= 2 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-each-number-as-the-smaller-one](v1-try-each-number-as-the-smaller-one/README.md) | Try each number as the smaller one | `O(n²)` | `O(1)` | [▶ animation](v1-try-each-number-as-the-smaller-one/animation/index.html) |
| [v2-sort-and-slide-a-window](v2-sort-and-slide-a-window/README.md) | Sort and slide a window | `O(n log n)` | `O(1)` | [▶ animation](v2-sort-and-slide-a-window/animation/index.html) |
| [v3-count-pairs-of-adjacent-values](v3-count-pairs-of-adjacent-values/README.md) | Count pairs of adjacent values | `O(n)` | `O(n)` | [▶ animation](v3-count-pairs-of-adjacent-values/animation/index.html) |
