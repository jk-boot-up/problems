# 66. Plus One

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/plus-one/)

## Problem

A large integer is given as an array of `digits` (most significant first, no leading zeros). Add one and return the resulting digits.

**Example**
```
[1,2,3] → [1,2,4],   [4,3,2,1] → [4,3,2,2],   [9] → [1,0]
```

**Constraints**
* `1 <= digits.length <= 100`; `0 <= digits[i] <= 9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-convert-to-a-large-integer](v1-convert-to-a-large-integer/README.md) | Convert to a large integer | `O(n²)` | `O(n)` | [▶ animation](v1-convert-to-a-large-integer/animation/index.html) |
| [v2-carry-from-the-right](v2-carry-from-the-right/README.md) | Carry from the right | `O(n)` | `O(1)` | [▶ animation](v2-carry-from-the-right/animation/index.html) |
