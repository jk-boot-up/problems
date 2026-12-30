# 2009. Minimum Number of Operations to Make Array Continuous

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-operations-to-make-array-continuous/)

## Problem

In one operation, replace any element by any integer. `nums` is continuous if all elements are different and `max - min == n - 1`. Return the fewest operations.

**Example**
```
[4,2,5,3]        → 0
[1,2,3,5,6]      → 1
[1,10,100,1000]  → 3
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-start](v1-try-every-start/README.md) | Try every start | `O(n²)` | `O(n)` | [▶ animation](v1-try-every-start/animation/index.html) |
| [v2-keep-as-many-values-as-possible](v2-keep-as-many-values-as-possible/README.md) | Keep as many values as possible | `O(n log n)` | `O(1)` | [▶ animation](v2-keep-as-many-values-as-possible/animation/index.html) |
