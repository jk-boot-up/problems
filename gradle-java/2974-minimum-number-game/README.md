# 2974. Minimum Number Game

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-game/)

## Problem

In every round, Alice removes the smallest number, then Bob removes the next smallest one. After that, Bob appends his number to `arr` first, then Alice appends hers. This goes on until `nums` is empty. Return `arr`.

**Example**
```
[5,4,2,3] → [3,2,5,4]
[2,5]     → [5,2]
```

**Constraints**
* `2 <= n <= 100`, `n` even

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-the-smallest-number-each-time](v1-search-the-smallest-number-each-time/README.md) | Search the smallest number each time | `O(n²)` | `O(n)` | [▶ animation](v1-search-the-smallest-number-each-time/animation/index.html) |
| [v2-sort-and-swap-pairs](v2-sort-and-swap-pairs/README.md) | Sort and swap pairs | `O(n log n)` | `O(n)` | [▶ animation](v2-sort-and-swap-pairs/animation/index.html) |
