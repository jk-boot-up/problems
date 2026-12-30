# 2429. Minimize XOR

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimize-xor/)

## Problem

Find the number `x` that has as many 1 bits as `num2` and for which `x XOR num1` is smallest.

**Example**
```
num1 = 3, num2 = 5  → 3
num1 = 1, num2 = 12 → 3
```

**Constraints**
* `1 <= num1, num2 <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-build-from-the-top](v1-build-from-the-top/README.md) | Build from the top | `O(log n)` | `O(1)` | [▶ animation](v1-build-from-the-top/animation/index.html) |
| [v2-correct-the-number-of-ones](v2-correct-the-number-of-ones/README.md) | Correct the number of ones | `O(log n)` | `O(1)` | [▶ animation](v2-correct-the-number-of-ones/animation/index.html) |
