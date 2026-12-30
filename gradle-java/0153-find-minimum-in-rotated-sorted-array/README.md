# 153. Find Minimum in Rotated Sorted Array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/)

## Problem

A sorted array of **unique** values was rotated between 1 and n times. Return its minimum element in O(log n).

**Example**
```
[3,4,5,1,2] → 1,  [4,5,6,7,0,1,2] → 0,  [11,13,15,17] → 11
```

**Constraints**
* `1 <= n <= 5000`; values are unique.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-look-for-the-break](v1-look-for-the-break/README.md) | Look for the break | `O(n)` | `O(1)` | [▶ animation](v1-look-for-the-break/animation/index.html) |
| [v2-binary-search-against-the-right-end](v2-binary-search-against-the-right-end/README.md) | Binary search against the right end | `O(log n)` | `O(1)` | [▶ animation](v2-binary-search-against-the-right-end/animation/index.html) |
