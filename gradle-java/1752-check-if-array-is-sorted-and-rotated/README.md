# 1752. Check if Array Is Sorted and Rotated

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/check-if-array-is-sorted-and-rotated/)

## Problem

Return `true` if `nums` is a non-decreasing array rotated by any number of positions (also zero).

**Example**
```
[3,4,5,1,2] → true
[2,1,3,4]   → false
[1,2,3]     → true
```

**Constraints**
* `1 <= nums.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-rotation](v1-try-every-rotation/README.md) | Try every rotation | `O(n²)` | `O(1)` | [▶ animation](v1-try-every-rotation/animation/index.html) |
| [v2-count-the-drops](v2-count-the-drops/README.md) | Count the drops | `O(n)` | `O(1)` | [▶ animation](v2-count-the-drops/animation/index.html) |
