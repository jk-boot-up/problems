# 1717. Maximum Score From Removing Substrings

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-score-from-removing-substrings/)

## Problem

Removing a substring `"ab"` gives `x` points, removing `"ba"` gives `y` points. Repeat as often as possible. Return the largest total.

**Example**
```
"cdbcbbaaabab", x = 4, y = 5   → 19
"aabbaaxybbaabb", x = 5, y = 4 → 20
```

**Constraints**
* `1 <= s.length <= 10^5`, `1 <= x, y <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-two-passes-with-a-stack](v1-two-passes-with-a-stack/README.md) | Two passes with a stack | `O(n)` | `O(n)` | [▶ animation](v1-two-passes-with-a-stack/animation/index.html) |
| [v2-two-counters](v2-two-counters/README.md) | Two counters | `O(n)` | `O(1)` | [▶ animation](v2-two-counters/animation/index.html) |
