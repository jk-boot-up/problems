# 415. Add Strings

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/add-strings/)

## Problem

Given two non-negative integers as strings, return their sum as a string, without converting the inputs to numbers.

**Example**
```
"11"  + "123" → "134"
"456" + "77"  → "533"
"0"   + "0"   → "0"
```

**Constraints**
* `1 <= length <= 10^4`; no leading zeros except `"0"`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-pad-with-zeros-first](v1-pad-with-zeros-first/README.md) | Pad with zeros first | `O(max(m, n))` | `O(max(m, n))` | [▶ animation](v1-pad-with-zeros-first/animation/index.html) |
| [v2-digit-by-digit-with-carry](v2-digit-by-digit-with-carry/README.md) | Digit-by-digit with carry | `O(max(m, n))` | `O(max(m, n))` | [▶ animation](v2-digit-by-digit-with-carry/animation/index.html) |
