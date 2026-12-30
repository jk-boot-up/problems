# 2574. Left and Right Sum Differences

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/left-and-right-sum-differences/)

## Problem

`leftSum[i]` is the sum of all numbers left of `i`, `rightSum[i]` the sum of all to its right. Return `|leftSum[i] - rightSum[i]|` for each index.

**Example**
```
[10,4,8,3] → [15,1,11,22]
[1]        → [0]
```

**Constraints**
* up to `1000` numbers

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-two-arrays](v1-two-arrays/README.md) | Two arrays | `O(n)` | `O(n)` | [▶ animation](v1-two-arrays/animation/index.html) |
| [v2-one-running-difference](v2-one-running-difference/README.md) | One running difference | `O(n)` | `O(1)` | [▶ animation](v2-one-running-difference/animation/index.html) |
