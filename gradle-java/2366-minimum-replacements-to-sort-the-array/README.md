# 2366. Minimum Replacements to Sort the Array

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-replacements-to-sort-the-array/)

## Problem

One operation replaces an element by two positive numbers with the same sum. Return the fewest operations after which `nums` is sorted in non-decreasing order.

**Example**
```
[3,9,3]     → 2   (9 becomes 3 + 3 + 3)
[1,2,3,4,5] → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-the-number-of-parts](v1-search-the-number-of-parts/README.md) | Search the number of parts | `O(n · V)` | `O(1)` | [▶ animation](v1-search-the-number-of-parts/animation/index.html) |
| [v2-from-the-right-split-evenly](v2-from-the-right-split-evenly/README.md) | From the right, split evenly | `O(n)` | `O(1)` | [▶ animation](v2-from-the-right-split-evenly/animation/index.html) |
