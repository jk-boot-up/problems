# 1481. Least Number of Unique Integers after K Removals

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/least-number-of-unique-integers-after-k-removals/)

## Problem

Remove exactly `k` elements from `arr`. Return the smallest possible number of different values that remain.

**Example**
```
[5,5,4], k = 1         → 1
[4,3,1,1,3,3,2], k = 3 → 2
```

**Constraints**
* `1 <= arr.length <= 10^5`, `0 <= k <= arr.length`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-the-counts](v1-sort-the-counts/README.md) | Sort the counts | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-the-counts/animation/index.html) |
| [v2-remove-rare-values-first-with-buckets](v2-remove-rare-values-first-with-buckets/README.md) | Remove rare values first, with buckets | `O(n)` | `O(n)` | [▶ animation](v2-remove-rare-values-first-with-buckets/animation/index.html) |
