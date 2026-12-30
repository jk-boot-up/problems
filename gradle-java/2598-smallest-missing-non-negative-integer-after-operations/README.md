# 2598. Smallest Missing Non-negative Integer After Operations

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/smallest-missing-non-negative-integer-after-operations/)

## Problem

In one operation, add `value` to an element or subtract it. Any number of operations is allowed. Return the largest possible smallest missing non-negative integer.

**Example**
```
[1,-10,7,13,6,8], value = 5 → 4
[1,-10,7,13,6,8], value = 7 → 2
```

**Constraints**
* `1 <= nums.length, value <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-an-element-for-each-number](v1-search-an-element-for-each-number/README.md) | Search an element for each number | `O(n²)` | `O(n)` | [▶ animation](v1-search-an-element-for-each-number/animation/index.html) |
| [v2-count-the-remainders](v2-count-the-remainders/README.md) | Count the remainders | `O(n + value)` | `O(value)` | [▶ animation](v2-count-the-remainders/animation/index.html) |
