# 628. Maximum Product of Three Numbers

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-product-of-three-numbers/)

## Problem

Return the maximum product of three numbers in `nums`.

**Example**
```
[1,2,3] → 6,   [1,2,3,4] → 24,   [-1,-2,-3] → -6,   [-10,-10,1,3,2] → 300
```

**Constraints**
* `3 <= nums.length <= 10^4`; `-1000 <= nums[i] <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-all-triples](v1-test-all-triples/README.md) | Test all triples | `O(n³)` | `O(1)` | [▶ animation](v1-test-all-triples/animation/index.html) |
| [v2-sort-and-compare-two-candidates](v2-sort-and-compare-two-candidates/README.md) | Sort and compare two candidates | `O(n log n)` | `O(1)` | [▶ animation](v2-sort-and-compare-two-candidates/animation/index.html) |
| [v3-track-top-three-and-bottom-two](v3-track-top-three-and-bottom-two/README.md) | Track top three and bottom two | `O(n)` | `O(1)` | [▶ animation](v3-track-top-three-and-bottom-two/animation/index.html) |
