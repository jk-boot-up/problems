# 1458. Max Dot Product of Two Subsequences

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-dot-product-of-two-subsequences/)

## Problem

Choose non-empty subsequences of equal length from `nums1` and `nums2`. Return the largest possible dot product.

**Example**
```
[2,1,-2,5], [3,0,-6] → 18   (2·3 + (-2)·(-6))
[3,-2], [2,-6,7]     → 21
[-1,-1], [1,1]       → -1
```

**Constraints**
* up to `500` numbers each, from `-1000` to `1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-choose-every-next-pair](v1-choose-every-next-pair/README.md) | Choose every next pair | `O(2^(n+m))` | `O(n)` | [▶ animation](v1-choose-every-next-pair/animation/index.html) |
| [v2-pairs-of-prefixes](v2-pairs-of-prefixes/README.md) | Pairs of prefixes | `O(n · m)` | `O(m)` | [▶ animation](v2-pairs-of-prefixes/animation/index.html) |
