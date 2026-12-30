# 2551. Put Marbles in Bags

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/put-marbles-in-bags/)

## Problem

Split `weights` into `k` non-empty contiguous bags. A bag from `i` to `j` costs `weights[i] + weights[j]`; the score is the sum of all costs. Return the difference between the largest and the smallest possible score.

**Example**
```
[1,3,5,1], k = 2 → 4
[1,3], k = 2     → 0
```

**Constraints**
* `1 <= k <= weights.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-dp-over-bags](v1-dp-over-bags/README.md) | DP over bags | `O(k · n²)` | `O(n)` | [▶ animation](v1-dp-over-bags/animation/index.html) |
| [v2-sort-the-cut-costs](v2-sort-the-cut-costs/README.md) | Sort the cut costs | `O(n log n)` | `O(n)` | [▶ animation](v2-sort-the-cut-costs/animation/index.html) |
