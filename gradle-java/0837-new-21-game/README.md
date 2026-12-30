# 837. New 21 Game

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/new-21-game/)

## Problem

Alice starts with 0 points and draws numbers from `1` to `maxPts`, all equally likely, while she has fewer than `k` points. Return the probability that she ends with at most `n` points.

**Example**
```
n = 10, k = 1, maxPts = 10  → 1.0
n = 6, k = 1, maxPts = 10   → 0.6
n = 21, k = 17, maxPts = 10 → 0.73278
```

**Constraints**
* `0 <= k <= n <= 10^4`, `1 <= maxPts <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-average-over-all-draws](v1-average-over-all-draws/README.md) | Average over all draws | `O(k · maxPts)` | `O(k + maxPts)` | [▶ animation](v1-average-over-all-draws/animation/index.html) |
| [v2-sum-of-the-last-probabilities](v2-sum-of-the-last-probabilities/README.md) | Sum of the last probabilities | `O(n)` | `O(n)` | [▶ animation](v2-sum-of-the-last-probabilities/animation/index.html) |
