# 462. Minimum Moves to Equal Array Elements II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-moves-to-equal-array-elements-ii/)

## Problem

One move adds or subtracts 1 from an element. Return the fewest moves that make all elements equal.

**Example**
```
[1,2,3]    → 2
[1,10,2,9] → 16
```

**Constraints**
* `1 <= n <= 10^5`, `-10^9 <= nums[i] <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-and-pair-the-ends](v1-sort-and-pair-the-ends/README.md) | Sort and pair the ends | `O(n log n)` | `O(1)` | [▶ animation](v1-sort-and-pair-the-ends/animation/index.html) |
| [v2-quickselect-the-median](v2-quickselect-the-median/README.md) | Quickselect the median | `O(n)` | `O(1)` | [▶ animation](v2-quickselect-the-median/animation/index.html) |
