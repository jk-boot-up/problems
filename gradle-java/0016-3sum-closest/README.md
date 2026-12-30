# 16. 3Sum Closest

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/3sum-closest/)

## Problem

Find three numbers in `nums` whose sum is closest to `target` and return that sum. Exactly one answer exists.

**Example**
```
nums = [-1,2,1,-4], target = 1 → 2   (-1 + 2 + 1)
nums = [0,0,0], target = 1     → 0
```

**Constraints**
* `3 <= nums.length <= 500`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-all-triples](v1-test-all-triples/README.md) | Test all triples | `O(n³)` | `O(1)` | [▶ animation](v1-test-all-triples/animation/index.html) |
| [v2-sort-two-pointers](v2-sort-two-pointers/README.md) | Sort + two pointers | `O(n²)` | `O(log n)` | [▶ animation](v2-sort-two-pointers/animation/index.html) |
