# 2264. Largest 3-Same-Digit Number in String

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-3-same-digit-number-in-string/)

## Problem

A good integer is a substring of three equal digits. Return the largest one as a string, or `""`.

**Example**
```
"6777133339" → "777"
"2300019"    → "000"
"42352338"   → ""
```

**Constraints**
* `3 <= num.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-999-down-to-000](v1-try-999-down-to-000/README.md) | Try 999 down to 000 | `O(n)` | `O(1)` | [▶ animation](v1-try-999-down-to-000/animation/index.html) |
| [v2-compare-with-the-two-before](v2-compare-with-the-two-before/README.md) | Compare with the two before | `O(n)` | `O(1)` | [▶ animation](v2-compare-with-the-two-before/animation/index.html) |
