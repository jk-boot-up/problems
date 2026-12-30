# 216. Combination Sum III

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/combination-sum-iii/)

## Problem

Find all combinations of `k` **distinct** digits from `1` to `9` that add up to `n`. Return each combination once, in any order.

**Example**
```
k = 3, n = 7 → [[1,2,4]]
k = 3, n = 9 → [[1,2,6],[1,3,5],[2,3,4]]
k = 4, n = 1 → []
```

**Constraints**
* `2 <= k <= 9`, `1 <= n <= 60`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-all-bit-patterns](v1-test-all-bit-patterns/README.md) | Test all bit patterns | `O(2⁹ · 9)` | `O(1)` | [▶ animation](v1-test-all-bit-patterns/animation/index.html) |
| [v2-backtracking-over-digits-1-9](v2-backtracking-over-digits-1-9/README.md) | Backtracking over digits 1–9 | `O(C(9, k) · k)` | `O(k)` | [▶ animation](v2-backtracking-over-digits-1-9/animation/index.html) |
