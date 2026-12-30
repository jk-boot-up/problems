# 1480. Running Sum of 1d Array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/running-sum-of-1d-array/)

## Problem

Return the running sum: `runningSum[i] = nums[0] + … + nums[i]`.

**Example**
```
[1,2,3,4] → [1,3,6,10],   [1,1,1,1,1] → [1,2,3,4,5]
```

**Constraints**
* `1 <= nums.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-add-from-the-beginning-each-time](v1-add-from-the-beginning-each-time/README.md) | Add from the beginning each time | `O(n²)` | `O(n)` | [▶ animation](v1-add-from-the-beginning-each-time/animation/index.html) |
| [v2-prefix-sums](v2-prefix-sums/README.md) | Prefix sums | `O(n)` | `O(1)` | [▶ animation](v2-prefix-sums/animation/index.html) |
