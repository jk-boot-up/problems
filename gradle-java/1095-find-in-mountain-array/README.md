# 1095. Find in Mountain Array

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-in-mountain-array/)

## Problem

A mountain array rises strictly to a peak and then falls strictly. It can only be read by `get(index)` and `length()`, with at most 100 calls of `get`. Return the smallest index with the value `target`, or -1.

**Example**
```
[1,2,3,4,5,3,1], target = 3 → 2
[0,1,2,4,2,1], target = 3   → -1
```

**Constraints**
* `3 <= length <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-read-from-the-left](v1-read-from-the-left/README.md) | Read from the left | `O(n)` | `O(1)` | [▶ animation](v1-read-from-the-left/animation/index.html) |
| [v2-three-binary-searches](v2-three-binary-searches/README.md) | Three binary searches | `O(log n)` | `O(1)` | [▶ animation](v2-three-binary-searches/animation/index.html) |
