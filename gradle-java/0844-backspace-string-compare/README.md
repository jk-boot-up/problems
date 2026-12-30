# 844. Backspace String Compare

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/backspace-string-compare/)

## Problem

`#` is a backspace. Return `true` if `s` and `t` are equal after typing both into empty editors.

**Example**
```
"ab#c", "ad#c" → true,   "ab##", "c#d#" → true,   "a#c", "b" → false
```

**Constraints**
* `1 <= s.length, t.length <= 200`

**Follow-up:** O(n) time and O(1) space.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-build-both-results](v1-build-both-results/README.md) | Build both results | `O(m + n)` | `O(m + n)` | [▶ animation](v1-build-both-results/animation/index.html) |
| [v2-backward-two-pointers](v2-backward-two-pointers/README.md) | Backward two pointers | `O(m + n)` | `O(1)` | [▶ animation](v2-backward-two-pointers/animation/index.html) |
