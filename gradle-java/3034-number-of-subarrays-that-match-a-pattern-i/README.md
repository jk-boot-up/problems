# 3034. Number of Subarrays That Match a Pattern I

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** String Matching &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-subarrays-that-match-a-pattern-i/)

## Problem

`pattern[k]` is 1, 0 or -1 for "next element is larger, equal, smaller". Return how many subarrays of `nums` of length `m + 1` match the pattern of length `m`.

**Example**
```
[1,2,3,4,5,6], pattern = [1,1]       → 4
[1,4,4,1,3,5,5,3], pattern = [1,0,-1] → 2
```

**Constraints**
* `2 <= n <= 100`, `1 <= m < n`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-at-every-start](v1-compare-at-every-start/README.md) | Compare at every start | `O(n · m)` | `O(1)` | [▶ animation](v1-compare-at-every-start/animation/index.html) |
| [v2-search-with-the-kmp-algorithm](v2-search-with-the-kmp-algorithm/README.md) | Search with the KMP algorithm | `O(n + m)` | `O(m)` | [▶ animation](v2-search-with-the-kmp-algorithm/animation/index.html) |
