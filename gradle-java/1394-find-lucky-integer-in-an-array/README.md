# 1394. Find Lucky Integer in an Array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-lucky-integer-in-an-array/)

## Problem

An integer is lucky if it occurs exactly as often as its value. Return the largest lucky integer in `arr`, or -1.

**Example**
```
[2,2,3,4]     → 2
[1,2,2,3,3,3] → 3
[2,2,2,3,3]   → -1
```

**Constraints**
* `1 <= arr.length <= 500`, `1 <= arr[i] <= 500`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-and-measure-groups](v1-sort-and-measure-groups/README.md) | Sort and measure groups | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-and-measure-groups/animation/index.html) |
| [v2-count-then-search-from-the-top](v2-count-then-search-from-the-top/README.md) | Count, then search from the top | `O(n)` | `O(n)` | [▶ animation](v2-count-then-search-from-the-top/animation/index.html) |
