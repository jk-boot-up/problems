# 154. Find Minimum in Rotated Sorted Array II

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array-ii/)

## Problem

A sorted array that may contain **duplicates** was rotated. Return its minimum value.

**Example**
```
[1,3,5] → 1,   [2,2,2,0,1] → 0,   [3,1,3] → 1
```

**Constraints**
* `1 <= n <= 5000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-the-drop](v1-search-the-drop/README.md) | Search the drop | `O(n)` | `O(1)` | [▶ animation](v1-search-the-drop/animation/index.html) |
| [v2-binary-search-with-duplicate-shrinking](v2-binary-search-with-duplicate-shrinking/README.md) | Binary search with duplicate shrinking | `O(n)` | `O(1)` | [▶ animation](v2-binary-search-with-duplicate-shrinking/animation/index.html) |
