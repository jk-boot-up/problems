# 697. Degree of an Array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/degree-of-an-array/)

## Problem

The degree of an array is the highest number of times any value occurs. Return the length of the shortest contiguous subarray of `nums` with the same degree as `nums`.

**Example**
```
[1,2,2,3,1]      → 2
[1,2,2,3,1,4,2]  → 6
```

**Constraints**
* `1 <= nums.length <= 50000`, `0 <= nums[i] < 50000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-measure-every-subarray](v1-measure-every-subarray/README.md) | Measure every subarray | `O(n²)` | `O(n)` | [▶ animation](v1-measure-every-subarray/animation/index.html) |
| [v2-first-index-and-count-per-value](v2-first-index-and-count-per-value/README.md) | First index and count per value | `O(n)` | `O(n)` | [▶ animation](v2-first-index-and-count-per-value/animation/index.html) |
