# 1674. Minimum Moves to Make Array Complementary

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-moves-to-make-array-complementary/)

## Problem

`n` is even. One move replaces an element with any number from 1 to `limit`. All sums `nums[i] + nums[n - 1 - i]` must become equal. Return the smallest number of moves.

**Example**
```
[1,2,4,3], limit = 4 → 1
[1,2,2,1], limit = 2 → 2
[1,2,1,2], limit = 2 → 0
```

**Constraints**
* `2 <= n <= 10^5`, `limit <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-every-target-sum](v1-test-every-target-sum/README.md) | Test every target sum | `O(n · limit)` | `O(1)` | [▶ animation](v1-test-every-target-sum/animation/index.html) |
| [v2-difference-array-over-the-target-sum](v2-difference-array-over-the-target-sum/README.md) | Difference array over the target sum | `O(n + limit)` | `O(limit)` | [▶ animation](v2-difference-array-over-the-target-sum/animation/index.html) |
