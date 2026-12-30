# 862. Shortest Subarray with Sum at Least K

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Queue &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/)

## Problem

`nums` may contain negative numbers. Return the length of the shortest non-empty contiguous subarray with a sum of at least `k`, or -1.

**Example**
```
[1], k = 1      → 1
[1,2], k = 4    → -1
[2,-1,2], k = 3 → 3
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= k <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sum-from-every-start](v1-sum-from-every-start/README.md) | Sum from every start | `O(n²)` | `O(1)` | [▶ animation](v1-sum-from-every-start/animation/index.html) |
| [v2-monotonic-deque-of-prefix-sums](v2-monotonic-deque-of-prefix-sums/README.md) | Monotonic deque of prefix sums | `O(n)` | `O(n)` | [▶ animation](v2-monotonic-deque-of-prefix-sums/animation/index.html) |
