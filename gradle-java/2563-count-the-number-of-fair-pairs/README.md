# 2563. Count the Number of Fair Pairs

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-the-number-of-fair-pairs/)

## Problem

Return the number of pairs `i < j` with `lower <= nums[i] + nums[j] <= upper`.

**Example**
```
[0,1,7,4,4,5], lower = 3, upper = 6 → 6
[1,7,9,2,5], lower = 11, upper = 11 → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-all-pairs](v1-test-all-pairs/README.md) | Test all pairs | `O(n²)` | `O(1)` | [▶ animation](v1-test-all-pairs/animation/index.html) |
| [v2-count-pairs-below-a-limit-twice](v2-count-pairs-below-a-limit-twice/README.md) | Count pairs below a limit twice | `O(n log n)` | `O(1)` | [▶ animation](v2-count-pairs-below-a-limit-twice/animation/index.html) |
