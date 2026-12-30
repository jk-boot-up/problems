# 2040. Kth Smallest Product of Two Sorted Arrays

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/kth-smallest-product-of-two-sorted-arrays/)

## Problem

Both arrays are sorted and may contain negative numbers. Return the `k`-th smallest of all products `nums1[i] * nums2[j]` (`k` starts at 1).

**Example**
```
[2,5], [3,4], k = 2                → 8
[-4,-2,0,3], [2,4], k = 6          → 0
[-2,-1,0,1,2], [-3,-1,2,4,5], k = 3 → -6
```

**Constraints**
* up to `5 * 10^4` numbers each, values from `-10^5` to `10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-all-products](v1-sort-all-products/README.md) | Sort all products | `O(n · m · log(n · m))` | `O(n · m)` | [▶ animation](v1-sort-all-products/animation/index.html) |
| [v2-search-the-value](v2-search-the-value/README.md) | Search the value | `O(n · log m · log R)` | `O(1)` | [▶ animation](v2-search-the-value/animation/index.html) |
