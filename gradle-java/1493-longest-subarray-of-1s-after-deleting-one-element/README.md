# 1493. Longest Subarray of 1's After Deleting One Element

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/)

## Problem

Delete exactly one element from a binary array. Return the length of the longest non-empty subarray of only `1`s in the result (0 if none).

**Example**
```
[1,1,0,1] → 3,   [0,1,1,1,0,1,1,0,1] → 5,   [1,1,1] → 2
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-ones-on-both-sides](v1-ones-on-both-sides/README.md) | Ones on both sides | `O(n)` | `O(n)` | [▶ animation](v1-ones-on-both-sides/animation/index.html) |
| [v2-sliding-window-with-one-zero](v2-sliding-window-with-one-zero/README.md) | Sliding window with one zero | `O(n)` | `O(1)` | [▶ animation](v2-sliding-window-with-one-zero/animation/index.html) |
