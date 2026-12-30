# 81. Search in Rotated Sorted Array II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/search-in-rotated-sorted-array-ii/)

## Problem

A sorted array, possibly with **duplicates**, was rotated. Return `true` if `target` is in it.

**Example**
```
nums = [2,5,6,0,0,1,2]: target 0 → true, target 3 → false
```

**Constraints**
* `1 <= nums.length <= 5000`

**Follow-up:** duplicates can make the worst case linear — why?

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-linear-search](v1-linear-search/README.md) | Linear search | `O(n)` | `O(1)` | [▶ animation](v1-linear-search/animation/index.html) |
| [v2-binary-search-with-duplicate-skipping](v2-binary-search-with-duplicate-skipping/README.md) | Binary search with duplicate skipping | `O(n)` | `O(1)` | [▶ animation](v2-binary-search-with-duplicate-skipping/animation/index.html) |
