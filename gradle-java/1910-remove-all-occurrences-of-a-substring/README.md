# 1910. Remove All Occurrences of a Substring

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-all-occurrences-of-a-substring/)

## Problem

While `s` contains `part`, remove its leftmost occurrence. Return the result.

**Example**
```
s = "daabcbaabcbc", part = "abc" → "dab"
s = "axxxxyyyyb",   part = "xy"  → "ab"
```

**Constraints**
* `1 <= s.length, part.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-and-cut](v1-search-and-cut/README.md) | Search and cut | `O(n² / m)` | `O(n)` | [▶ animation](v1-search-and-cut/animation/index.html) |
| [v2-kmp-state-on-a-stack](v2-kmp-state-on-a-stack/README.md) | KMP state on a stack | `O(n + m)` | `O(n + m)` | [▶ animation](v2-kmp-state-on-a-stack/animation/index.html) |
