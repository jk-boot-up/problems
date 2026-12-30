# 1446. Consecutive Characters

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/consecutive-characters/)

## Problem

Return the length of the longest substring that consists of only one letter.

**Example**
```
"leetcode"           → 2
"abbcccddddeeeeedcba" → 5
```

**Constraints**
* `1 <= s.length <= 500`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-extend-from-each-index](v1-extend-from-each-index/README.md) | Extend from each index | `O(n²)` | `O(1)` | [▶ animation](v1-extend-from-each-index/animation/index.html) |
| [v2-length-of-the-current-run](v2-length-of-the-current-run/README.md) | Length of the current run | `O(n)` | `O(1)` | [▶ animation](v2-length-of-the-current-run/animation/index.html) |
