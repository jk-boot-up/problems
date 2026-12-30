# 1081. Smallest Subsequence of Distinct Characters

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/smallest-subsequence-of-distinct-characters/)

## Problem

Return the smallest subsequence of `s` (alphabetically) that contains every distinct character of `s` exactly once.

**Example**
```
"bcabc"    → "abc"
"cbacdcbc" → "acdb"
```

**Constraints**
* `1 <= s.length <= 1000`, lowercase letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-subsequences](v1-try-all-subsequences/README.md) | Try all subsequences | `O(n · 2^n)` | `O(n)` | [▶ animation](v1-try-all-subsequences/animation/index.html) |
| [v2-greedy-stack](v2-greedy-stack/README.md) | Greedy stack | `O(n)` | `O(1)` | [▶ animation](v2-greedy-stack/animation/index.html) |
