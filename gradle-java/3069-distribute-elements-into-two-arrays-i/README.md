# 3069. Distribute Elements Into Two Arrays I

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Simulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/distribute-elements-into-two-arrays-i/)

## Problem

The first number goes to `arr1`, the second to `arr2`. Every further number goes to `arr1` if the last element of `arr1` is larger than that of `arr2`, otherwise to `arr2`. Return `arr1` followed by `arr2`.

**Example**
```
[2,1,3]   → [2,3,1]
[5,4,3,8] → [5,3,4,8]
```

**Constraints**
* `3 <= nums.length <= 50`, all numbers differ

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-one-array-from-both-ends](v1-one-array-from-both-ends/README.md) | One array from both ends | `O(n)` | `O(1)` | [▶ animation](v1-one-array-from-both-ends/animation/index.html) |
| [v2-two-lists](v2-two-lists/README.md) | Two lists | `O(n)` | `O(n)` | [▶ animation](v2-two-lists/animation/index.html) |
