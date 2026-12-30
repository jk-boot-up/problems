# 1929. Concatenation of Array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/concatenation-of-array/)

## Problem

Return `ans` of length `2n` with `ans[i] = ans[i + n] = nums[i]`.

**Example**
```
[1,2,1]   → [1,2,1,1,2,1]
[1,3,2,1] → [1,3,2,1,1,3,2,1]
```

**Constraints**
* `1 <= n <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-write-both-copies](v1-write-both-copies/README.md) | Write both copies | `O(n)` | `O(n)` | [▶ animation](v1-write-both-copies/animation/index.html) |
| [v2-copy-whole-blocks](v2-copy-whole-blocks/README.md) | Copy whole blocks | `O(n)` | `O(n)` | [▶ animation](v2-copy-whole-blocks/animation/index.html) |
