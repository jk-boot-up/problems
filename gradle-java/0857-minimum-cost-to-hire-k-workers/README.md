# 857. Minimum Cost to Hire K Workers

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-cost-to-hire-k-workers/)

## Problem

Hire exactly `k` workers. Everyone must be paid in proportion to their quality within the group and at least the own minimum wage. Return the smallest total cost.

**Example**
```
quality = [10,20,5], wage = [70,50,30], k = 2       → 105.0
quality = [3,1,10,10,1], wage = [4,8,2,2,7], k = 3  → 30.66667
```

**Constraints**
* `1 <= k <= n <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-worker-as-the-rate](v1-try-every-worker-as-the-rate/README.md) | Try every worker as the rate | `O(n² log n)` | `O(n)` | [▶ animation](v1-try-every-worker-as-the-rate/animation/index.html) |
| [v2-sort-by-wage-ratio-heap-of-qualities](v2-sort-by-wage-ratio-heap-of-qualities/README.md) | Sort by wage ratio, heap of qualities | `O(n log n)` | `O(n)` | [▶ animation](v2-sort-by-wage-ratio-heap-of-qualities/animation/index.html) |
