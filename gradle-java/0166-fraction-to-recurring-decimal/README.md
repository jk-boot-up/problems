# 166. Fraction to Recurring Decimal

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/fraction-to-recurring-decimal/)

## Problem

Given two integers `numerator` and `denominator`, return the fraction as a string. If the fractional part repeats, wrap the repeating
part in parentheses.

**Example**
```
1 / 2    → "0.5"
2 / 1    → "2"
4 / 333  → "0.(012)"
1 / 6    → "0.1(6)"
-50 / 8  → "-6.25"
```

**Constraints**
* `-2^31 <= numerator, denominator <= 2^31 - 1`, `denominator != 0`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-repeated-remainders-in-a-list](v1-search-repeated-remainders-in-a-list/README.md) | Search repeated remainders in a list | `O(d²)` | `O(d)` | [▶ animation](v1-search-repeated-remainders-in-a-list/animation/index.html) |
| [v2-long-division-with-a-remainder-map](v2-long-division-with-a-remainder-map/README.md) | Long division with a remainder map | `O(d)` | `O(d)` | [▶ animation](v2-long-division-with-a-remainder-map/animation/index.html) |
