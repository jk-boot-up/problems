# 1365. How Many Numbers Are Smaller Than the Current Number

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/how-many-numbers-are-smaller-than-the-current-number/)

## Problem

For each `nums[i]`, return how many other values in `nums` are strictly smaller.

**Example**
```
[8,1,2,2,3] → [4,0,1,1,3],   [6,5,4,8] → [2,1,0,3],   [7,7,7,7] → [0,0,0,0]
```

**Constraints**
* `2 <= nums.length <= 500`; `0 <= nums[i] <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-all-pairs](v1-compare-all-pairs/README.md) | Compare all pairs | `O(n²)` | `O(1)` | [▶ animation](v1-compare-all-pairs/animation/index.html) |
| [v2-position-in-sorted-order](v2-position-in-sorted-order/README.md) | Position in sorted order | `O(n log n)` | `O(n)` | [▶ animation](v2-position-in-sorted-order/animation/index.html) |
| [v3-counting-sort-prefix-sums](v3-counting-sort-prefix-sums/README.md) | Counting sort prefix sums | `O(n + R)` | `O(R)` | [▶ animation](v3-counting-sort-prefix-sums/animation/index.html) |
