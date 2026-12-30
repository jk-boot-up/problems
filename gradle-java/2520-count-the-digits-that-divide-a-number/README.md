# 2520. Count the Digits That Divide a Number

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-the-digits-that-divide-a-number/)

## Problem

Return how many digits of `num` divide `num`; repeated digits count each time. `num` contains no 0.

**Example**
```
7    → 1
121  → 2
1248 → 4
```

**Constraints**
* `1 <= num <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-each-digit-once](v1-count-each-digit-once/README.md) | Count each digit once | `O(log num)` | `O(1)` | [▶ animation](v1-count-each-digit-once/animation/index.html) |
| [v2-split-off-the-digits](v2-split-off-the-digits/README.md) | Split off the digits | `O(log num)` | `O(1)` | [▶ animation](v2-split-off-the-digits/animation/index.html) |
