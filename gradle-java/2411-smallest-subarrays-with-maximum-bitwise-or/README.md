# 2411. Smallest Subarrays With Maximum Bitwise OR

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/smallest-subarrays-with-maximum-bitwise-or/)

## Problem

For each start `i`, return the length of the shortest subarray beginning at `i` that has the largest possible OR of all subarrays from `i`.

**Example**
```
[1,0,2,1,3] → [3,3,2,2,1]
[1,2]       → [2,1]
```

**Constraints**
* up to `10^5` numbers up to `10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-extend-until-nothing-is-missing](v1-extend-until-nothing-is-missing/README.md) | Extend until nothing is missing | `O(n²)` | `O(n)` | [▶ animation](v1-extend-until-nothing-is-missing/animation/index.html) |
| [v2-next-place-of-every-bit](v2-next-place-of-every-bit/README.md) | Next place of every bit | `O(30 · n)` | `O(1)` | [▶ animation](v2-next-place-of-every-bit/animation/index.html) |
