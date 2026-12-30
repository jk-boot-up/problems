# 1356. Sort Integers by The Number of 1 Bits

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sort-integers-by-the-number-of-1-bits/)

## Problem

Sort the numbers by the count of ones in their binary representation; for equal counts, by value.

**Example**
```
[0,1,2,3,4,5,6,7,8] → [0,1,2,4,8,3,5,6,7]
```

**Constraints**
* up to `500` numbers up to `10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-insertion-sort-with-two-criteria](v1-insertion-sort-with-two-criteria/README.md) | Insertion sort with two criteria | `O(n²)` | `O(1)` | [▶ animation](v1-insertion-sort-with-two-criteria/animation/index.html) |
| [v2-one-number-as-the-key](v2-one-number-as-the-key/README.md) | One number as the key | `O(n log n)` | `O(n)` | [▶ animation](v2-one-number-as-the-key/animation/index.html) |
