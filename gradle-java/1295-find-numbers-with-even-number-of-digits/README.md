# 1295. Find Numbers with Even Number of Digits

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-numbers-with-even-number-of-digits/)

## Problem

Return how many numbers in `nums` have an even number of digits.

**Example**
```
[12,345,2,6,7896] → 2,   [555,901,482,1771] → 1
```

**Constraints**
* `1 <= nums[i] <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-length-of-the-text](v1-length-of-the-text/README.md) | Length of the text | `O(n · log M)` | `O(log M)` | [▶ animation](v1-length-of-the-text/animation/index.html) |
| [v2-digit-counting](v2-digit-counting/README.md) | Digit counting | `O(n log M)` | `O(1)` | [▶ animation](v2-digit-counting/animation/index.html) |
