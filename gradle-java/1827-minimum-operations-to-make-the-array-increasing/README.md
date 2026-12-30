# 1827. Minimum Operations to Make the Array Increasing

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-operations-to-make-the-array-increasing/)

## Problem

One operation adds 1 to an element. Return the smallest number of operations that make `nums` strictly increasing.

**Example**
```
[1,1,1]     → 3
[1,5,2,4,1] → 14
```

**Constraints**
* `1 <= nums.length <= 5000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compute-the-final-value-directly](v1-compute-the-final-value-directly/README.md) | Compute the final value directly | `O(n)` | `O(1)` | [▶ animation](v1-compute-the-final-value-directly/animation/index.html) |
| [v2-raise-only-what-is-necessary](v2-raise-only-what-is-necessary/README.md) | Raise only what is necessary | `O(n)` | `O(1)` | [▶ animation](v2-raise-only-what-is-necessary/animation/index.html) |
