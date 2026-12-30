# 1590. Make Sum Divisible by P

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/make-sum-divisible-by-p/)

## Problem

Remove the shortest subarray (possibly empty, but not the whole array) so that the sum of the rest is divisible by `p`. Return its length or -1.

**Example**
```
[3,1,4,2], p = 6 → 1   (remove 4)
[6,3,5,2], p = 9 → 2   (remove 5, 2)
[1,2,3], p = 3   → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= p <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-parts-by-length](v1-try-all-parts-by-length/README.md) | Try all parts by length | `O(n²)` | `O(1)` | [▶ animation](v1-try-all-parts-by-length/animation/index.html) |
| [v2-last-position-of-each-remainder](v2-last-position-of-each-remainder/README.md) | Last position of each remainder | `O(n)` | `O(n)` | [▶ animation](v2-last-position-of-each-remainder/animation/index.html) |
