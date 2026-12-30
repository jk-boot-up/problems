# 451. Sort Characters By Frequency

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sort-characters-by-frequency/)

## Problem

Sort a string so that characters appearing more often come first; equal characters stay together. Among characters with the same count,
this project lists them in character-code order.

**Example**
```
"tree"   → "eert"
"cccaaa" → "aaaccc"
"Aabb"   → "bbAa"
```

**Constraints**
* `1 <= s.length <= 5 * 10^5`; letters and digits

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-the-characters](v1-sort-the-characters/README.md) | Sort the characters | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-the-characters/animation/index.html) |
| [v2-bucket-sort-by-count](v2-bucket-sort-by-count/README.md) | Bucket sort by count | `O(n)` | `O(n)` | [▶ animation](v2-bucket-sort-by-count/animation/index.html) |
