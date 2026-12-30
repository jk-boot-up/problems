# 704. Binary Search

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-search/)

## Problem

Given a sorted array of **distinct** integers and a `target`, return its index or `-1`, in O(log n).

**Example**
```
nums = [-1,0,3,5,9,12]:  target 9 → 4,  target 2 → -1
```

**Constraints**
* `1 <= nums.length <= 10^4`; sorted ascending and distinct.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-linear-search](v1-linear-search/README.md) | Linear search | `O(n)` | `O(1)` | [▶ animation](v1-linear-search/animation/index.html) |
| [v2-classic-binary-search](v2-classic-binary-search/README.md) | Classic binary search | `O(log n)` | `O(1)` | [▶ animation](v2-classic-binary-search/animation/index.html) |
