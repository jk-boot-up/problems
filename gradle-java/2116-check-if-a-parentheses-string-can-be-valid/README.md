# 2116. Check if a Parentheses String Can Be Valid

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/check-if-a-parentheses-string-can-be-valid/)

## Problem

`locked[i] = '1'` means that `s[i]` is fixed; the other brackets may be changed freely. Return whether `s` can become a valid parentheses string.

**Example**
```
s = "))()))", locked = "010100" → true
s = "()()", locked = "0000"     → true
s = ")", locked = "0"           → false
```

**Constraints**
* `1 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-two-stacks](v1-two-stacks/README.md) | Two stacks | `O(n)` | `O(n)` | [▶ animation](v1-two-stacks/animation/index.html) |
| [v2-range-of-possible-balances](v2-range-of-possible-balances/README.md) | Range of possible balances | `O(n)` | `O(1)` | [▶ animation](v2-range-of-possible-balances/animation/index.html) |
