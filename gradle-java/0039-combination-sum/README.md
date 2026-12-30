# 39. Combination Sum

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/combination-sum/)

## Problem

Given **distinct** positive `candidates` and a `target`, return all unique combinations whose sum is `target`. Each candidate may be
used **any number of times**. Two combinations are different if some number is used a different number of times.

**Example**
```
Input:  candidates = [2,3,6,7], target = 7
Output: [[2,2,3],[7]]
```

**Constraints**
* `1 <= candidates.length <= 30`; `2 <= candidates[i] <= 40`; `1 <= target <= 40`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-build-up-by-sums](v1-build-up-by-sums/README.md) | Build up by sums | `O(T · C)` | `O(T · C)` | [▶ animation](v1-build-up-by-sums/animation/index.html) |
| [v2-sorted-backtracking](v2-sorted-backtracking/README.md) | Sorted backtracking | `O(N^(T/M))` | `O(T/M)` | [▶ animation](v2-sorted-backtracking/animation/index.html) |
