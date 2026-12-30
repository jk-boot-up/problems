# 132. Palindrome Partitioning II

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/palindrome-partitioning-ii/)

## Problem

Return the minimum number of cuts needed to partition `s` so that every piece is a palindrome.

**Example**
```
"aab" → 1 ("aa" | "b"),   "a" → 0,   "ab" → 1
```

**Constraints**
* `1 <= s.length <= 2000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion-over-the-first-part](v1-recursion-over-the-first-part/README.md) | Recursion over the first part | `O(n · 2ⁿ)` | `O(n)` | [▶ animation](v1-recursion-over-the-first-part/animation/index.html) |
| [v2-centre-expansion-cut-dp](v2-centre-expansion-cut-dp/README.md) | Centre expansion + cut DP | `O(n²)` | `O(n)` | [▶ animation](v2-centre-expansion-cut-dp/animation/index.html) |
