# 171. Excel Sheet Column Number

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/excel-sheet-column-number/)

## Problem

Given a column title as shown in a spreadsheet, return its column number (`A → 1`, `Z → 26`, `AA → 27`, …).

**Example**
```
"A"  → 1
"AB" → 28
"ZY" → 701
```

**Constraints**
* `1 <= columnTitle.length <= 7`, upper-case letters, value at most `2^31 - 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-place-values-from-the-right](v1-place-values-from-the-right/README.md) | Place values from the right | `O(n)` | `O(1)` | [▶ animation](v1-place-values-from-the-right/animation/index.html) |
| [v2-horner-s-rule-in-base-26](v2-horner-s-rule-in-base-26/README.md) | Horner's rule in base 26 | `O(n)` | `O(1)` | [▶ animation](v2-horner-s-rule-in-base-26/animation/index.html) |
