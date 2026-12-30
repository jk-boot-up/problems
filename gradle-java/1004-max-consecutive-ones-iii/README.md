# 1004. Max Consecutive Ones III

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-consecutive-ones-iii/)

## Problem

Given a binary array and an integer `k`, return the longest run of `1`s you can get by flipping at most `k` zeros.

**Example**
```
nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2 → 6
nums = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], k = 3 → 10
```

**Constraints**
* `1 <= nums.length <= 10^5`; `0 <= k <= nums.length`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-extend-from-each-start](v1-extend-from-each-start/README.md) | Extend from each start | `O(n²)` | `O(1)` | [▶ animation](v1-extend-from-each-start/animation/index.html) |
| [v2-sliding-window-with-a-zero-budget](v2-sliding-window-with-a-zero-budget/README.md) | Sliding window with a zero budget | `O(n)` | `O(1)` | [▶ animation](v2-sliding-window-with-a-zero-budget/animation/index.html) |
