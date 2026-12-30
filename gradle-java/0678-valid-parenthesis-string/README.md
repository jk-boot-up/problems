# 678. Valid Parenthesis String

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/valid-parenthesis-string/)

## Problem

`s` contains `(`, `)` and `*`, where `*` can be `(`, `)` or empty. Return `true` if some choice makes `s` a valid parentheses string.

**Example**
```
"()" → true,   "(*)" → true,   "(*))" → true,   ")(" → false
```

**Constraints**
* `1 <= s.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-all-possible-balances](v1-all-possible-balances/README.md) | All possible balances | `O(n²)` | `O(n)` | [▶ animation](v1-all-possible-balances/animation/index.html) |
| [v2-range-of-open-counts](v2-range-of-open-counts/README.md) | Range of open counts | `O(n)` | `O(1)` | [▶ animation](v2-range-of-open-counts/animation/index.html) |
