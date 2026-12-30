# 1574. Shortest Subarray to be Removed to Make Array Sorted

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-subarray-to-be-removed-to-make-array-sorted/)

## Problem

Remove one subarray (possibly empty) so that the remaining elements never fall. Return its smallest length.

**Example**
```
[1,2,3,10,4,2,3,5] → 3   (remove [10,4,2])
[5,4,3,2,1]        → 4
[1,2,3]            → 0
```

**Constraints**
* `1 <= arr.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-binary-search-in-the-sorted-end](v1-binary-search-in-the-sorted-end/README.md) | Binary search in the sorted end | `O(n log n)` | `O(1)` | [▶ animation](v1-binary-search-in-the-sorted-end/animation/index.html) |
| [v2-join-a-prefix-and-a-suffix](v2-join-a-prefix-and-a-suffix/README.md) | Join a prefix and a suffix | `O(n)` | `O(1)` | [▶ animation](v2-join-a-prefix-and-a-suffix/animation/index.html) |
