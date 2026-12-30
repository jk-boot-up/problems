# 1482. Minimum Number of Days to Make m Bouquets

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/)

## Problem

Flower `i` blooms on day `bloomDay[i]`. A bouquet needs `k` neighbouring flowers. Return the first day on which `m` bouquets can be made, or -1 if that is impossible.

**Example**
```
[1,10,3,10,2], m = 3, k = 1      → 3
[1,10,3,10,2], m = 3, k = 2      → -1
[7,7,7,7,12,7,7], m = 2, k = 3   → 12
```

**Constraints**
* `1 <= n <= 10^5`, `1 <= bloomDay[i] <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-the-bloom-days-in-order](v1-try-the-bloom-days-in-order/README.md) | Try the bloom days in order | `O(n²)` | `O(n)` | [▶ animation](v1-try-the-bloom-days-in-order/animation/index.html) |
| [v2-binary-search-on-the-day](v2-binary-search-on-the-day/README.md) | Binary search on the day | `O(n log D)` | `O(1)` | [▶ animation](v2-binary-search-on-the-day/animation/index.html) |
