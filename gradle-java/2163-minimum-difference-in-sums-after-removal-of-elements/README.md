# 2163. Minimum Difference in Sums After Removal of Elements

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-difference-in-sums-after-removal-of-elements/)

## Problem

`nums` has `3n` elements. Remove `n` of them; of the rest (in order), the first `n` form the first part and the others the second. Return the smallest possible `sum(first) - sum(second)`.

**Example**
```
[3,1,2]       → -1
[7,9,5,8,1,3] → 1
```

**Constraints**
* `1 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-both-sides-for-each-border](v1-sort-both-sides-for-each-border/README.md) | Sort both sides for each border | `O(n² log n)` | `O(n)` | [▶ animation](v1-sort-both-sides-for-each-border/animation/index.html) |
| [v2-two-heaps-from-both-ends](v2-two-heaps-from-both-ends/README.md) | Two heaps from both ends | `O(n log n)` | `O(n)` | [▶ animation](v2-two-heaps-from-both-ends/animation/index.html) |
