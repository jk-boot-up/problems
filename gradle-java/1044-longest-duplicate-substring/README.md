# 1044. Longest Duplicate Substring

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** String Matching &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-duplicate-substring/)

## Problem

Return the longest substring that occurs at least twice in `s` (the occurrences may overlap), or `""`.

**Example**
```
"banana" → "ana"
"abcd"   → ""
```

**Constraints**
* `2 <= s.length <= 3 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-all-pairs-of-starts](v1-compare-all-pairs-of-starts/README.md) | Compare all pairs of starts | `O(n²)` | `O(n)` | [▶ animation](v1-compare-all-pairs-of-starts/animation/index.html) |
| [v2-binary-search-with-a-rolling-hash](v2-binary-search-with-a-rolling-hash/README.md) | Binary search with a rolling hash | `O(n log n)` | `O(n)` | [▶ animation](v2-binary-search-with-a-rolling-hash/animation/index.html) |
