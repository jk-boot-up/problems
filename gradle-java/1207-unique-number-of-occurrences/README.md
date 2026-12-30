# 1207. Unique Number of Occurrences

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/unique-number-of-occurrences/)

## Problem

Return `true` if the number of occurrences of each value in `arr` is unique.

**Example**
```
[1,2,2,1,1,3] → true (counts 3, 2, 1),   [1,2] → false
```

**Constraints**
* `1 <= arr.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-twice](v1-sort-twice/README.md) | Sort twice | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-twice/animation/index.html) |
| [v2-counts-set-of-counts](v2-counts-set-of-counts/README.md) | Counts + set of counts | `O(n)` | `O(n)` | [▶ animation](v2-counts-set-of-counts/animation/index.html) |
