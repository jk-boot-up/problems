# 1865. Finding Pairs With a Certain Sum

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/finding-pairs-with-a-certain-sum/)

## Problem

`add(index, val)` increases `nums2[index]` by `val`. `count(tot)` returns the number of pairs `(i, j)` with `nums1[i] + nums2[j] == tot`.

**Example**
```
nums1 = [1,1,2,2,2,3], nums2 = [1,4,5,2,5,4]
count(7) → 8, add(3,2), count(8) → 2, count(4) → 1
```

**Constraints**
* `nums1` up to `1000`, `nums2` up to `10^5` elements; up to `1000` calls of each method

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-all-pairs](v1-compare-all-pairs/README.md) | Compare all pairs | `O(m · n)` | `O(1)` | [▶ animation](v1-compare-all-pairs/animation/index.html) |
| [v2-count-the-values-of-the-larger-array](v2-count-the-values-of-the-larger-array/README.md) | Count the values of the larger array | `O(m)` | `O(n)` | [▶ animation](v2-count-the-values-of-the-larger-array/animation/index.html) |
