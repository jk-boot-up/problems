# 405. Convert a Number to Hexadecimal

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/convert-a-number-to-hexadecimal/)

## Problem

Return the 32-bit number `num` in hexadecimal notation with lowercase letters and without leading zeros. Negative numbers use two's complement. Library methods for this conversion are not allowed.

**Example**
```
26 → "1a"
-1 → "ffffffff"
```

**Constraints**
* `-2^31 <= num <= 2^31 - 1`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-divide-by-16](v1-divide-by-16/README.md) | Divide by 16 | `O(1)` | `O(1)` | [▶ animation](v1-divide-by-16/animation/index.html) |
| [v2-four-bits-per-digit](v2-four-bits-per-digit/README.md) | Four bits per digit | `O(1)` | `O(1)` | [▶ animation](v2-four-bits-per-digit/animation/index.html) |
