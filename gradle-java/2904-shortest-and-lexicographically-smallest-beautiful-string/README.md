# 2904. Shortest and Lexicographically Smallest Beautiful String

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-and-lexicographically-smallest-beautiful-string/)

## Problem

A substring of the binary string `s` is beautiful if it contains exactly `k` ones. Return the shortest beautiful substring; among several, the lexicographically smallest one; `""` if there is none.

**Example**
```
"100011001", k = 3 → "11001"
"1011", k = 2      → "11"
"000", k = 1       → ""
```

**Constraints**
* `1 <= s.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-all-substrings-by-length](v1-all-substrings-by-length/README.md) | All substrings by length | `O(n³)` | `O(n)` | [▶ animation](v1-all-substrings-by-length/animation/index.html) |
| [v2-window-from-one-to-one](v2-window-from-one-to-one/README.md) | Window from one to one | `O(n²)` | `O(n)` | [▶ animation](v2-window-from-one-to-one/animation/index.html) |
