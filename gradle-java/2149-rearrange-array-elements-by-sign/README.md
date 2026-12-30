# 2149. Rearrange Array Elements by Sign

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rearrange-array-elements-by-sign/)

## Problem

`nums` has equally many positive and negative numbers. Return an array that starts with a positive number and alternates the signs, keeping the order within each sign.

**Example**
```
[3,1,-2,-5,2,-4] → [3,-2,1,-5,2,-4]
[-1,1]           → [1,-1]
```

**Constraints**
* `2 <= nums.length <= 2 * 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-separate-then-merge](v1-separate-then-merge/README.md) | Separate, then merge | `O(n)` | `O(n)` | [▶ animation](v1-separate-then-merge/animation/index.html) |
| [v2-two-write-positions](v2-two-write-positions/README.md) | Two write positions | `O(n)` | `O(n)` | [▶ animation](v2-two-write-positions/animation/index.html) |
