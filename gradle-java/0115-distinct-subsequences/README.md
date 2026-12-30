# 115. Distinct Subsequences

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/distinct-subsequences/)

## Problem

Return the number of distinct **subsequences** of `s` that equal `t` (the answer fits in 32 bits).

**Example**
```
s = "rabbbit", t = "rabbit" → 3
s = "babgbag", t = "bag"    → 5
```

**Constraints**
* `1 <= s.length, t.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion](v1-recursion/README.md) | Recursion | `O(2^m)` | `O(m)` | [▶ animation](v1-recursion/animation/index.html) |
| [v2-1d-dp](v2-1d-dp/README.md) | 1D DP | `O(m·n)` | `O(n)` | [▶ animation](v2-1d-dp/animation/index.html) |
