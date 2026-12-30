# 493. Reverse Pairs

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Divide & Conquer &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-pairs/)

## Problem

Return the number of pairs `i < j` with `nums[i] > 2 * nums[j]`.

**Example**
```
[1,3,2,3,1] → 2
[2,4,3,5,1] → 3
```

**Constraints**
* `1 <= nums.length <= 5 * 10^4`, values fit in `int`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-all-pairs](v1-all-pairs/README.md) | All pairs | `O(n²)` | `O(1)` | [▶ animation](v1-all-pairs/animation/index.html) |
| [v2-fenwick-tree-over-sorted-values](v2-fenwick-tree-over-sorted-values/README.md) | Fenwick tree over sorted values | `O(n log n)` | `O(n)` | [▶ animation](v2-fenwick-tree-over-sorted-values/animation/index.html) |
| [v3-merge-sort-with-counting](v3-merge-sort-with-counting/README.md) | Merge sort with counting | `O(n log n)` | `O(n)` | [▶ animation](v3-merge-sort-with-counting/animation/index.html) |
