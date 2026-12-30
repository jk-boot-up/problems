# 940. Distinct Subsequences II

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/distinct-subsequences-ii/)

## Problem

Return the number of different non-empty subsequences of `s`, modulo `10^9 + 7`.

**Example**
```
"abc" → 7
"aba" → 6   (a, b, ab, ba, aa, aba)
"aaa" → 3
```

**Constraints**
* `1 <= s.length <= 2000`, lowercase letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-collect-them-in-a-set](v1-collect-them-in-a-set/README.md) | Collect them in a set | `O(n · 2^n)` | `O(n · 2^n)` | [▶ animation](v1-collect-them-in-a-set/animation/index.html) |
| [v2-count-by-last-letter](v2-count-by-last-letter/README.md) | Count by last letter | `O(n)` | `O(1)` | [▶ animation](v2-count-by-last-letter/animation/index.html) |
