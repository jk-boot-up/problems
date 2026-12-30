# 1347. Minimum Number of Steps to Make Two Strings Anagram

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-steps-to-make-two-strings-anagram/)

## Problem

In one step you may replace any character of `t`. `s` and `t` have the same length. Return the minimum number of steps to make `t` an anagram of `s`.

**Example**
```
s = "bab", t = "aba"            → 1
s = "leetcode", t = "practice"  → 5
s = "anagram", t = "mangaar"    → 0
```

**Constraints**
* `1 <= s.length <= 5 * 10^4`, lowercase letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-cross-out-matching-letters](v1-cross-out-matching-letters/README.md) | Cross out matching letters | `O(n²)` | `O(n)` | [▶ animation](v1-cross-out-matching-letters/animation/index.html) |
| [v2-count-the-surplus](v2-count-the-surplus/README.md) | Count the surplus | `O(n)` | `O(1)` | [▶ animation](v2-count-the-surplus/animation/index.html) |
