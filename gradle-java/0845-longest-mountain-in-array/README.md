# 845. Longest Mountain in Array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-mountain-in-array/)

## Problem

A mountain has at least 3 elements, rises strictly to a peak and then falls strictly. Return the length of the longest contiguous mountain in `arr`, or 0.

**Example**
```
[2,1,4,7,3,2,5] → 5   (1,4,7,3,2)
[2,2,2]         → 0
```

**Constraints**
* `1 <= arr.length <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-lengths-of-both-slopes](v1-lengths-of-both-slopes/README.md) | Lengths of both slopes | `O(n)` | `O(n)` | [▶ animation](v1-lengths-of-both-slopes/animation/index.html) |
| [v2-climb-and-descend](v2-climb-and-descend/README.md) | Climb and descend | `O(n)` | `O(1)` | [▶ animation](v2-climb-and-descend/animation/index.html) |
