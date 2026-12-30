# 2529. Maximum Count of Positive Integer and Negative Integer

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-count-of-positive-integer-and-negative-integer/)

## Problem

`nums` is sorted in ascending order. Return the larger of the number of positive and the number of negative integers (0 is neither).

**Example**
```
[-2,-1,-1,1,2,3]   → 3
[-3,-2,-1,0,0,1,2] → 3
[5,20,66,1314]     → 4
```

**Constraints**
* `1 <= nums.length <= 2000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-in-one-pass](v1-count-in-one-pass/README.md) | Count in one pass | `O(n)` | `O(1)` | [▶ animation](v1-count-in-one-pass/animation/index.html) |
| [v2-two-borders-by-binary-search](v2-two-borders-by-binary-search/README.md) | Two borders by binary search | `O(log n)` | `O(1)` | [▶ animation](v2-two-borders-by-binary-search/animation/index.html) |
