# 3191. Minimum Operations to Make Binary Array Elements Equal to One I

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-operations-to-make-binary-array-elements-equal-to-one-i/)

## Problem

One operation flips three consecutive elements of a binary array. Return the fewest operations that make all elements 1, or -1.

**Example**
```
[0,1,1,1,0,0] → 3
[0,1,1,1]     → -1
```

**Constraints**
* `3 <= nums.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-flip-in-a-copy](v1-flip-in-a-copy/README.md) | Flip in a copy | `O(n)` | `O(n)` | [▶ animation](v1-flip-in-a-copy/animation/index.html) |
| [v2-carry-the-active-flips](v2-carry-the-active-flips/README.md) | Carry the active flips | `O(n)` | `O(1)` | [▶ animation](v2-carry-the-active-flips/animation/index.html) |
