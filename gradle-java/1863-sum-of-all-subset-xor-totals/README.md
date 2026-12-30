# 1863. Sum of All Subset XOR Totals

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-all-subset-xor-totals/)

## Problem

Return the sum of the XOR of all subsets of `nums`. The empty subset gives 0; equal subsets from different places count separately.

**Example**
```
[1,3]         → 6    (0 + 1 + 3 + 2)
[5,1,6]       → 28
[3,4,5,6,7,8] → 480
```

**Constraints**
* `1 <= nums.length <= 12`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-take-or-leave](v1-take-or-leave/README.md) | Take or leave | `O(2^n)` | `O(n)` | [▶ animation](v1-take-or-leave/animation/index.html) |
| [v2-each-bit-counts-in-half-of-the-subsets](v2-each-bit-counts-in-half-of-the-subsets/README.md) | Each bit counts in half of the subsets | `O(n)` | `O(1)` | [▶ animation](v2-each-bit-counts-in-half-of-the-subsets/animation/index.html) |
