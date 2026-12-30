# 1092. Shortest Common Supersequence

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-common-supersequence/)

## Problem

Return a shortest string that has both `str1` and `str2` as subsequences. Any one is accepted.

**Example**
```
"abac", "cab"          → "cabac"
"aaaaaaaa", "aaaaaaaa" → "aaaaaaaa"
```

**Constraints**
* up to `1000` letters each

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-store-the-strings-themselves](v1-store-the-strings-themselves/README.md) | Store the strings themselves | `O(n · m · (n + m))` | `O(m · (n + m))` | [▶ animation](v1-store-the-strings-themselves/animation/index.html) |
| [v2-common-letters-once](v2-common-letters-once/README.md) | Common letters once | `O(n · m)` | `O(n · m)` | [▶ animation](v2-common-letters-once/animation/index.html) |
