# 1404. Number of Steps to Reduce a Number in Binary Representation to One

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-steps-to-reduce-a-number-in-binary-representation-to-one/)

## Problem

`s` is a number in binary. If it is even, divide it by 2; if it is odd, add 1. Return the number of steps until it is 1.

**Example**
```
"1101" → 6   (13, 14, 7, 8, 4, 2, 1)
"10"   → 1
"1"    → 0
```

**Constraints**
* `1 <= s.length <= 500`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-simulate-on-the-digits](v1-simulate-on-the-digits/README.md) | Simulate on the digits | `O(n²)` | `O(n)` | [▶ animation](v1-simulate-on-the-digits/animation/index.html) |
| [v2-count-with-a-carry](v2-count-with-a-carry/README.md) | Count with a carry | `O(n)` | `O(1)` | [▶ animation](v2-count-with-a-carry/animation/index.html) |
