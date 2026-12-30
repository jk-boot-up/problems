# 283. Move Zeroes

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/move-zeroes/)

## Problem

Move all `0`s in `nums` to the end **in place**, keeping the relative order of the non-zero values.

**Example**
```
[0,1,0,3,12] → [1,3,12,0,0]
```

**Constraints**
* `1 <= nums.length <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-copy-to-a-second-array](v1-copy-to-a-second-array/README.md) | Copy to a second array | `O(n)` | `O(n)` | [▶ animation](v1-copy-to-a-second-array/animation/index.html) |
| [v2-swap-with-write-pointer](v2-swap-with-write-pointer/README.md) | Swap with write pointer | `O(n)` | `O(1)` | [▶ animation](v2-swap-with-write-pointer/animation/index.html) |
