# 2657. Find the Prefix Common Array of Two Arrays

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-prefix-common-array-of-two-arrays/)

## Problem

`A` and `B` are permutations of `1 … n`. Return the array `C` in which `C[i]` is the number of values that occur in both `A[0..i]` and `B[0..i]`.

**Example**
```
A = [1,3,2,4], B = [3,1,2,4] → [0,2,3,4]
A = [2,3,1], B = [3,1,2]     → [0,1,3]
```

**Constraints**
* `1 <= n <= 50`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-intersect-bit-sets](v1-intersect-bit-sets/README.md) | Intersect bit sets | `O(n)` | `O(1)` | [▶ animation](v1-intersect-bit-sets/animation/index.html) |
| [v2-count-numbers-seen-twice](v2-count-numbers-seen-twice/README.md) | Count numbers seen twice | `O(n)` | `O(n)` | [▶ animation](v2-count-numbers-seen-twice/animation/index.html) |
