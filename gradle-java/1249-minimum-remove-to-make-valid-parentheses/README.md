# 1249. Minimum Remove to Make Valid Parentheses

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-remove-to-make-valid-parentheses/)

## Problem

Remove the minimum number of parentheses from `s` (letters stay) so that the result is valid. Return any valid result.

**Example**
```
"lee(t(c)o)de)" → "lee(t(c)o)de"
"a)b(c)d"       → "ab(c)d"
"))(("          → ""
```

**Constraints**
* `1 <= s.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-stack-of-open-indices](v1-stack-of-open-indices/README.md) | Stack of open indices | `O(n)` | `O(n)` | [▶ animation](v1-stack-of-open-indices/animation/index.html) |
| [v2-two-passes-with-counters](v2-two-passes-with-counters/README.md) | Two passes with counters | `O(n)` | `O(n)` | [▶ animation](v2-two-passes-with-counters/animation/index.html) |
