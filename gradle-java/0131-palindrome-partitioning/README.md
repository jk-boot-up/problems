# 131. Palindrome Partitioning

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/palindrome-partitioning/)

## Problem

Partition `s` so that every piece is a palindrome. Return all such partitions.

**Example**
```
"aab" → [["a","a","b"],["aa","b"]]
```

**Constraints**
* `1 <= s.length <= 16`; lowercase letters.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-all-cuts-as-bits](v1-all-cuts-as-bits/README.md) | All cuts as bits | `O(n · 2ⁿ)` | `O(n)` | [▶ animation](v1-all-cuts-as-bits/animation/index.html) |
| [v2-backtracking-over-prefixes](v2-backtracking-over-prefixes/README.md) | Backtracking over prefixes | `O(n · 2ⁿ)` | `O(n)` | [▶ animation](v2-backtracking-over-prefixes/animation/index.html) |
