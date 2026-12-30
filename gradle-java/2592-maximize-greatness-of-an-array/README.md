# 2592. Maximize Greatness of an Array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximize-greatness-of-an-array/)

## Problem

Rearrange `nums` into `perm`. The greatness is the number of indices with `perm[i] > nums[i]`. Return the largest possible greatness.

**Example**
```
[1,3,5,2,1,3,1] → 4
[1,2,3,4]       → 3
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-the-largest-frequency](v1-the-largest-frequency/README.md) | The largest frequency | `O(n)` | `O(n)` | [▶ animation](v1-the-largest-frequency/animation/index.html) |
| [v2-beat-the-smallest-open-value](v2-beat-the-smallest-open-value/README.md) | Beat the smallest open value | `O(n log n)` | `O(1)` | [▶ animation](v2-beat-the-smallest-open-value/animation/index.html) |
