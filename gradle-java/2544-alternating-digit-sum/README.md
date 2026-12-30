# 2544. Alternating Digit Sum

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/alternating-digit-sum/)

## Problem

The first (most significant) digit of `n` is positive, and the signs of the following digits alternate. Return the sum of all digits with their signs.

**Example**
```
521    → 4   (5 − 2 + 1)
111    → 1
886996 → 0
```

**Constraints**
* `1 <= n <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-read-the-text-from-the-left](v1-read-the-text-from-the-left/README.md) | Read the text from the left | `O(log n)` | `O(log n)` | [▶ animation](v1-read-the-text-from-the-left/animation/index.html) |
| [v2-from-the-right-without-knowing-the-length](v2-from-the-right-without-knowing-the-length/README.md) | From the right, without knowing the length | `O(log n)` | `O(1)` | [▶ animation](v2-from-the-right-without-knowing-the-length/animation/index.html) |
