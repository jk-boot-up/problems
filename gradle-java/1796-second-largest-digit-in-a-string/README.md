# 1796. Second Largest Digit in a String

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/second-largest-digit-in-a-string/)

## Problem

Return the second largest different digit that occurs in `s`, or -1.

**Example**
```
"dfa12321afd" → 2
"abc1111"     → -1
```

**Constraints**
* `1 <= s.length <= 500`, lowercase letters and digits

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-mark-the-digits](v1-mark-the-digits/README.md) | Mark the digits | `O(n)` | `O(1)` | [▶ animation](v1-mark-the-digits/animation/index.html) |
| [v2-keep-the-two-largest](v2-keep-the-two-largest/README.md) | Keep the two largest | `O(n)` | `O(1)` | [▶ animation](v2-keep-the-two-largest/animation/index.html) |
