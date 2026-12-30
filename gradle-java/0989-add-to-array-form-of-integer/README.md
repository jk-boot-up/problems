# 989. Add to Array-Form of Integer

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/add-to-array-form-of-integer/)

## Problem

`num` holds the digits of an integer from left to right. Return the digits of `num + k`.

**Example**
```
[1,2,0,0], k = 34 → [1,2,3,4]
[2,7,4], k = 181  → [4,5,5]
[2,1,5], k = 806  → [1,0,2,1]
```

**Constraints**
* up to `10^4` digits, `1 <= k <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-large-integers](v1-large-integers/README.md) | Large integers | `O(n²)` | `O(n)` | [▶ animation](v1-large-integers/animation/index.html) |
| [v2-the-number-is-the-carry](v2-the-number-is-the-carry/README.md) | The number is the carry | `O(n + log k)` | `O(1)` | [▶ animation](v2-the-number-is-the-carry/animation/index.html) |
