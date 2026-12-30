# 3010. Divide an Array Into Subarrays With Minimum Cost I

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/divide-an-array-into-subarrays-with-minimum-cost-i/)

## Problem

Divide `nums` into three consecutive non-empty parts. The cost of a part is its first element. Return the smallest total cost.

**Example**
```
[1,2,3,12] → 6
[5,4,3]    → 12
[10,3,1,1] → 12
```

**Constraints**
* `3 <= n <= 50`, `1 <= nums[i] <= 50`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-divisions](v1-try-all-divisions/README.md) | Try all divisions | `O(n²)` | `O(1)` | [▶ animation](v1-try-all-divisions/animation/index.html) |
| [v2-two-smallest-after-the-first](v2-two-smallest-after-the-first/README.md) | Two smallest after the first | `O(n)` | `O(1)` | [▶ animation](v2-two-smallest-after-the-first/animation/index.html) |
