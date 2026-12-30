# 1800. Maximum Ascending Subarray Sum

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-ascending-subarray-sum/)

## Problem

Return the largest sum of a strictly ascending subarray of positive numbers.

**Example**
```
[10,20,30,5,10,50]     → 65
[10,20,30,40,50]       → 150
[12,17,15,13,10,11,12] → 33
```

**Constraints**
* `1 <= nums.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-extend-from-each-start](v1-extend-from-each-start/README.md) | Extend from each start | `O(n²)` | `O(1)` | [▶ animation](v1-extend-from-each-start/animation/index.html) |
| [v2-restart-when-the-values-stop-rising](v2-restart-when-the-values-stop-rising/README.md) | Restart when the values stop rising | `O(n)` | `O(1)` | [▶ animation](v2-restart-when-the-values-stop-rising/animation/index.html) |
