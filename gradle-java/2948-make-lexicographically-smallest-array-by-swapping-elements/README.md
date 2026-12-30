# 2948. Make Lexicographically Smallest Array by Swapping Elements

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/make-lexicographically-smallest-array-by-swapping-elements/)

## Problem

You may swap `nums[i]` and `nums[j]` if they differ by at most `limit`, any number of times. Return the smallest array (compared from the left) you can reach.

**Example**
```
[1,5,3,9,8], limit = 2       → [1,3,5,8,9]
[1,7,6,18,2,1], limit = 3    → [1,6,7,18,1,2]
[1,7,28,19,10], limit = 3    → [1,7,28,19,10]
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i], limit <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-repeated-allowed-swaps](v1-repeated-allowed-swaps/README.md) | Repeated allowed swaps | `O(n³)` | `O(1)` | [▶ animation](v1-repeated-allowed-swaps/animation/index.html) |
| [v2-sort-and-cut-into-groups](v2-sort-and-cut-into-groups/README.md) | Sort and cut into groups | `O(n log n)` | `O(n)` | [▶ animation](v2-sort-and-cut-into-groups/animation/index.html) |
