# 424. Longest Repeating Character Replacement

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-repeating-character-replacement/)

## Problem

You may change at most `k` characters of `s` (uppercase letters). Return the length of the longest substring containing a single
repeated letter after the changes.

**Example**
```
s = "ABAB", k = 2 → 4,   s = "AABABBA", k = 1 → 4
```

**Constraints**
* `1 <= s.length <= 10^5`; `0 <= k <= s.length`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-extend-from-each-start](v1-extend-from-each-start/README.md) | Extend from each start | `O(n²)` | `O(1)` | [▶ animation](v1-extend-from-each-start/animation/index.html) |
| [v2-sliding-window-with-max-count](v2-sliding-window-with-max-count/README.md) | Sliding window with max count | `O(n)` | `O(1)` | [▶ animation](v2-sliding-window-with-max-count/animation/index.html) |
