# 1358. Number of Substrings Containing All Three Characters

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-substrings-containing-all-three-characters/)

## Problem

`s` consists of `a`, `b` and `c`. Return how many substrings contain each of the three letters at least once.

**Example**
```
"abcabc" → 10
"aaacb"  → 3
"abc"    → 1
```

**Constraints**
* `3 <= s.length <= 5 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-extend-from-every-start](v1-extend-from-every-start/README.md) | Extend from every start | `O(n²)` | `O(1)` | [▶ animation](v1-extend-from-every-start/animation/index.html) |
| [v2-last-position-of-each-letter](v2-last-position-of-each-letter/README.md) | Last position of each letter | `O(n)` | `O(1)` | [▶ animation](v2-last-position-of-each-letter/animation/index.html) |
