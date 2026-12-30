# 31. Next Permutation

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/next-permutation/)

## Problem

Rearrange `nums` **in place** into the next lexicographically greater permutation. If it is the largest permutation, rearrange it
into the smallest (ascending) one.

**Example**
```
[1,2,3] → [1,3,2],   [3,2,1] → [1,2,3],   [1,1,5] → [1,5,1]
```

**Constraints**
* `1 <= nums.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-the-last-possible-improvement](v1-search-the-last-possible-improvement/README.md) | Search the last possible improvement | `O(n²)` | `O(1)` | [▶ animation](v1-search-the-last-possible-improvement/animation/index.html) |
| [v2-pivot-swap-reverse](v2-pivot-swap-reverse/README.md) | Pivot, swap, reverse | `O(n)` | `O(1)` | [▶ animation](v2-pivot-swap-reverse/animation/index.html) |
