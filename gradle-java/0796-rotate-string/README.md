# 796. Rotate String

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** String Matching &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rotate-string/)

## Problem

A shift moves the first character of `s` to its end. Return `true` if `s` can become `goal` after some number of shifts.

**Example**
```
s = "abcde", goal = "cdeab" → true
s = "abcde", goal = "abced" → false
```

**Constraints**
* `1 <= s.length, goal.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-shift](v1-try-every-shift/README.md) | Try every shift | `O(n²)` | `O(1)` | [▶ animation](v1-try-every-shift/animation/index.html) |
| [v2-kmp-in-the-doubled-string](v2-kmp-in-the-doubled-string/README.md) | KMP in the doubled string | `O(n)` | `O(n)` | [▶ animation](v2-kmp-in-the-doubled-string/animation/index.html) |
