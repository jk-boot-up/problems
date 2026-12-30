# 961. N-Repeated Element in Size 2N Array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/n-repeated-element-in-size-2n-array/)

## Problem

`nums` has `2n` elements and `n + 1` different values; one value occurs `n` times. Return it.

**Example**
```
[1,2,3,3]         → 3
[2,1,2,5,3,2]     → 2
[5,1,5,2,5,3,5,4] → 5
```

**Constraints**
* `2 <= n <= 5000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-hash-set](v1-hash-set/README.md) | Hash set | `O(n)` | `O(n)` | [▶ animation](v1-hash-set/animation/index.html) |
| [v2-two-equal-elements-within-four-places](v2-two-equal-elements-within-four-places/README.md) | Two equal elements within four places | `O(n)` | `O(1)` | [▶ animation](v2-two-equal-elements-within-four-places/animation/index.html) |
