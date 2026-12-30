# 3090. Maximum Length Substring With Two Occurrences

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-length-substring-with-two-occurrences/)

## Problem

Return the length of the longest substring in which each letter occurs at most twice.

**Example**
```
"bcbbbcba" → 4   ("bcba")
"aaaa"     → 2
```

**Constraints**
* `2 <= s.length <= 100`, lowercase letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-extend-from-every-start](v1-extend-from-every-start/README.md) | Extend from every start | `O(n²)` | `O(1)` | [▶ animation](v1-extend-from-every-start/animation/index.html) |
| [v2-shrink-when-a-letter-occurs-three-times](v2-shrink-when-a-letter-occurs-three-times/README.md) | Shrink when a letter occurs three times | `O(n)` | `O(1)` | [▶ animation](v2-shrink-when-a-letter-occurs-three-times/animation/index.html) |
