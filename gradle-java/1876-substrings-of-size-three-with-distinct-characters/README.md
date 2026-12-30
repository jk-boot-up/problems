# 1876. Substrings of Size Three with Distinct Characters

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/substrings-of-size-three-with-distinct-characters/)

## Problem

Return how many substrings of length three have no repeated letter; equal substrings at different places count separately.

**Example**
```
"xyzzaz"    → 1
"aababcabc" → 4
```

**Constraints**
* `1 <= s.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-window-with-letter-counts](v1-window-with-letter-counts/README.md) | Window with letter counts | `O(n)` | `O(1)` | [▶ animation](v1-window-with-letter-counts/animation/index.html) |
| [v2-compare-three-letters](v2-compare-three-letters/README.md) | Compare three letters | `O(n)` | `O(1)` | [▶ animation](v2-compare-three-letters/animation/index.html) |
