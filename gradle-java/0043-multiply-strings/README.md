# 43. Multiply Strings

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/multiply-strings/)

## Problem

Multiply two non-negative integers given as strings and return the product as a string, without converting the inputs to integers.

**Example**
```
"2" × "3" = "6",   "123" × "456" = "56088"
```

**Constraints**
* `1 <= num1.length, num2.length <= 200`; no leading zeros except "0".

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-add-shifted-partial-products](v1-add-shifted-partial-products/README.md) | Add shifted partial products | `O(n · (m + n))` | `O(m + n)` | [▶ animation](v1-add-shifted-partial-products/animation/index.html) |
| [v2-grade-school-multiplication](v2-grade-school-multiplication/README.md) | Grade-school multiplication | `O(m·n)` | `O(m + n)` | [▶ animation](v2-grade-school-multiplication/animation/index.html) |
