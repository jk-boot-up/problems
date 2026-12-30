# 930. Binary Subarrays With Sum

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/binary-subarrays-with-sum/)

## Problem

Return how many non-empty subarrays of a binary array have the sum `goal`.

**Example**
```
[1,0,1,0,1], goal = 2 → 4
[0,0,0,0,0], goal = 0 → 15
```

**Constraints**
* `1 <= nums.length <= 3 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-all-subarrays](v1-all-subarrays/README.md) | All subarrays | `O(n²)` | `O(1)` | [▶ animation](v1-all-subarrays/animation/index.html) |
| [v2-prefix-sums](v2-prefix-sums/README.md) | Prefix sums | `O(n)` | `O(n)` | [▶ animation](v2-prefix-sums/animation/index.html) |
| [v3-at-most-goal-minus-at-most-goal-1](v3-at-most-goal-minus-at-most-goal-1/README.md) | At most goal minus at most goal − 1 | `O(n)` | `O(1)` | [▶ animation](v3-at-most-goal-minus-at-most-goal-1/animation/index.html) |
