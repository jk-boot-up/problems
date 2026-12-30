# 2439. Minimize Maximum of Array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimize-maximum-of-array/)

## Problem

One operation chooses an index `i > 0` with `nums[i] > 0`, decreases `nums[i]` by 1 and increases `nums[i-1]` by 1. Return the smallest possible maximum after any number of operations.

**Example**
```
[3,7,1,6] → 5
[10,1]    → 10
```

**Constraints**
* up to `10^5` numbers up to `10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-binary-search-over-the-maximum](v1-binary-search-over-the-maximum/README.md) | Binary search over the maximum | `O(n log V)` | `O(1)` | [▶ animation](v1-binary-search-over-the-maximum/animation/index.html) |
| [v2-average-of-each-prefix](v2-average-of-each-prefix/README.md) | Average of each prefix | `O(n)` | `O(1)` | [▶ animation](v2-average-of-each-prefix/animation/index.html) |
