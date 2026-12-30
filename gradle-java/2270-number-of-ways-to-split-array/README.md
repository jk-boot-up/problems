# 2270. Number of Ways to Split Array

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-ways-to-split-array/)

## Problem

A split at index `i` (with `0 <= i < n - 1`) is valid if the sum of the first `i + 1` numbers is at least the sum of the remaining ones. Return the number of valid splits.

**Example**
```
[10,4,-8,7] → 2
[2,3,1,0]   → 2
```

**Constraints**
* `2 <= n <= 10^5`, numbers from `-10^5` to `10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-add-up-both-sides-again](v1-add-up-both-sides-again/README.md) | Add up both sides again | `O(n²)` | `O(1)` | [▶ animation](v1-add-up-both-sides-again/animation/index.html) |
| [v2-running-left-sum](v2-running-left-sum/README.md) | Running left sum | `O(n)` | `O(1)` | [▶ animation](v2-running-left-sum/animation/index.html) |
