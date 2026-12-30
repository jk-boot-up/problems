# 1664. Ways to Make a Fair Array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/ways-to-make-a-fair-array/)

## Problem

Return the number of indices whose removal leaves an array in which the sum at even indices equals the sum at odd indices.

**Example**
```
[2,1,6,4] → 1   (remove index 1: 2 + 4 = 6)
[1,1,1]   → 3
[1,2,3]   → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-remove-and-add-up](v1-remove-and-add-up/README.md) | Remove and add up | `O(n²)` | `O(1)` | [▶ animation](v1-remove-and-add-up/animation/index.html) |
| [v2-sides-swap-after-the-removal](v2-sides-swap-after-the-removal/README.md) | Sides swap after the removal | `O(n)` | `O(1)` | [▶ animation](v2-sides-swap-after-the-removal/animation/index.html) |
