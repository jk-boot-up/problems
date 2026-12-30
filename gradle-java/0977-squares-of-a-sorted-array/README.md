# 977. Squares of a Sorted Array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/squares-of-a-sorted-array/)

## Problem

Given a sorted array (which may contain negatives), return the squares of its values in sorted order, in O(n).

**Example**
```
[-4,-1,0,3,10] → [0,1,9,16,100],   [-7,-3,2,3,11] → [4,9,9,49,121]
```

**Constraints**
* `1 <= nums.length <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-square-and-sort](v1-square-and-sort/README.md) | Square and sort | `O(n log n)` | `O(log n)` | [▶ animation](v1-square-and-sort/animation/index.html) |
| [v2-two-pointers-from-both-ends](v2-two-pointers-from-both-ends/README.md) | Two pointers from both ends | `O(n)` | `O(1)` | [▶ animation](v2-two-pointers-from-both-ends/animation/index.html) |
