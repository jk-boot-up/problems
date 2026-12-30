# 712. Minimum ASCII Delete Sum for Two Strings

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-ascii-delete-sum-for-two-strings/)

## Problem

Return the lowest total ASCII value of characters deleted from `s1` and `s2` to make the two strings equal.

**Example**
```
"sea", "eat"      → 231   (delete 's' = 115 and 't' = 116)
"delete", "leet"  → 403
```

**Constraints**
* `1 <= length <= 1000`, lower-case letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-keep-the-most-valuable-common-part](v1-keep-the-most-valuable-common-part/README.md) | Keep the most valuable common part | `O(m · n)` | `O(m · n)` | [▶ animation](v1-keep-the-most-valuable-common-part/animation/index.html) |
| [v2-dp-over-suffixes](v2-dp-over-suffixes/README.md) | DP over suffixes | `O(mn)` | `O(n)` | [▶ animation](v2-dp-over-suffixes/animation/index.html) |
