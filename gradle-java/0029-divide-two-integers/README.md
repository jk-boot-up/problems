# 29. Divide Two Integers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/divide-two-integers/)

## Problem

Divide two integers **without** using multiplication, division or mod. The quotient truncates toward zero. If the result overflows 32 bits,
return `2^31 - 1`.

**Example**
```
10 / 3 = 3,   7 / -3 = -2,   -2147483648 / -1 = 2147483647
```

**Constraints**
* `-2^31 <= dividend, divisor <= 2^31 - 1`; `divisor != 0`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-exponential-subtraction](v1-exponential-subtraction/README.md) | Exponential subtraction | `O(log² n)` | `O(1)` | [▶ animation](v1-exponential-subtraction/animation/index.html) |
| [v2-long-division-in-base-2](v2-long-division-in-base-2/README.md) | Long division in base 2 | `O(log n)` | `O(1)` | [▶ animation](v2-long-division-in-base-2/animation/index.html) |
