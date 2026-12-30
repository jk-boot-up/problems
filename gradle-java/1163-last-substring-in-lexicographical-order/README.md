# 1163. Last Substring in Lexicographical Order

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/last-substring-in-lexicographical-order/)

## Problem

Return the substring of `s` that comes last in alphabetical order.

**Example**
```
"abab"     → "bab"
"leetcode" → "tcode"
```

**Constraints**
* `1 <= s.length <= 4 * 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-all-suffixes](v1-compare-all-suffixes/README.md) | Compare all suffixes | `O(n²)` | `O(1)` | [▶ animation](v1-compare-all-suffixes/animation/index.html) |
| [v2-compare-two-candidates](v2-compare-two-candidates/README.md) | Compare two candidates | `O(n)` | `O(1)` | [▶ animation](v2-compare-two-candidates/animation/index.html) |
