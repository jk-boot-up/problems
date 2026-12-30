# 1526. Minimum Number of Increments on Subarrays to Form a Target Array

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-increments-on-subarrays-to-form-a-target-array/)

## Problem

Starting from zeros, one operation adds 1 to every element of a chosen subarray. Return the fewest operations that produce `target`.

**Example**
```
[1,2,3,2,1] → 3
[3,1,1,2]   → 4
[3,1,5,4,2] → 7
```

**Constraints**
* `1 <= target.length <= 10^5`, values up to `10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-divide-at-the-minimum](v1-divide-at-the-minimum/README.md) | Divide at the minimum | `O(n²)` | `O(n)` | [▶ animation](v1-divide-at-the-minimum/animation/index.html) |
| [v2-sum-of-all-rises](v2-sum-of-all-rises/README.md) | Sum of all rises | `O(n)` | `O(1)` | [▶ animation](v2-sum-of-all-rises/animation/index.html) |
