# 768. Max Chunks To Make Sorted II

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-chunks-to-make-sorted-ii/)

## Problem

Split `arr` into as many chunks as possible so that sorting each chunk separately gives the sorted array. Return the number of chunks.

**Example**
```
[5,4,3,2,1] → 1
[2,1,3,4,4] → 4
```

**Constraints**
* `1 <= arr.length <= 2000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-with-the-sorted-array](v1-compare-with-the-sorted-array/README.md) | Compare with the sorted array | `O(n log n)` | `O(n)` | [▶ animation](v1-compare-with-the-sorted-array/animation/index.html) |
| [v2-maximum-on-the-left-minimum-on-the-right](v2-maximum-on-the-left-minimum-on-the-right/README.md) | Maximum on the left, minimum on the right | `O(n)` | `O(n)` | [▶ animation](v2-maximum-on-the-left-minimum-on-the-right/animation/index.html) |
| [v3-stack-of-chunk-maxima](v3-stack-of-chunk-maxima/README.md) | Stack of chunk maxima | `O(n)` | `O(n)` | [▶ animation](v3-stack-of-chunk-maxima/animation/index.html) |
