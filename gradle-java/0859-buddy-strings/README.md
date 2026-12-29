# 859. Buddy Strings

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/buddy-strings/)

## Problem

Return whether swapping exactly two letters (at different indices) of `s` gives `goal`.

**Example**
```
"ab", "ba" → true
"ab", "ab" → false
"aa", "aa" → true
```

**Constraints**
* up to `2 * 10^4` lowercase letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation.

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-swap](v1-try-every-swap/README.md) | Try every swap | `O(n³)` | `O(n)` | [▶ animation](v1-try-every-swap/animation/index.html) |
| [v2-look-at-the-differences](v2-look-at-the-differences/README.md) | Look at the differences | `O(n)` | `O(1)` | [▶ animation](v2-look-at-the-differences/animation/index.html) |
