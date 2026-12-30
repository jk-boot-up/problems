# 40. Combination Sum II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/combination-sum-ii/)

## Problem

Find all unique combinations of `candidates` that sum to `target`. Each candidate may be used **once**; the input may contain duplicates,
but the output must not contain duplicate combinations.

**Example**
```
candidates = [10,1,2,7,6,1,5], target = 8 → [[1,1,6],[1,2,5],[1,7],[2,6]]
```

**Constraints**
* `1 <= candidates.length <= 100`; `1 <= target <= 30`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-all-selections-and-a-set](v1-all-selections-and-a-set/README.md) | All selections and a set | `O(2ⁿ · n)` | `O(2ⁿ · n)` | [▶ animation](v1-all-selections-and-a-set/animation/index.html) |
| [v2-sorted-backtracking-with-skips](v2-sorted-backtracking-with-skips/README.md) | Sorted backtracking with skips | `O(2ⁿ · n)` | `O(n)` | [▶ animation](v2-sorted-backtracking-with-skips/animation/index.html) |
