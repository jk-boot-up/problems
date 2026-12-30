# 67. Add Binary

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/add-binary/)

## Problem

Given two binary strings `a` and `b`, return their sum as a binary string.

**Example**
```
a = "11",   b = "1"    → "100"
a = "1010", b = "1011" → "10101"
```

**Constraints**
* `1 <= a.length, b.length <= 10^4`; no leading zeros except "0" itself.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-large-integers](v1-large-integers/README.md) | Large integers | `O(n²)` | `O(n)` | [▶ animation](v1-large-integers/animation/index.html) |
| [v2-right-to-left-with-carry](v2-right-to-left-with-carry/README.md) | Right-to-left with carry | `O(max(m, n))` | `O(max(m, n))` | [▶ animation](v2-right-to-left-with-carry/animation/index.html) |
