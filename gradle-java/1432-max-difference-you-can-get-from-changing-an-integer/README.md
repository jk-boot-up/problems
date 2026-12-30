# 1432. Max Difference You Can Get From Changing an Integer

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-difference-you-can-get-from-changing-an-integer/)

## Problem

Choose a digit `x` and a digit `y` and replace every `x` in `num` by `y`. Do this twice independently, giving `a` and `b`; no leading zero is allowed. Return the largest `a - b`.

**Example**
```
555 → 888   (999 − 111)
9   → 8
```

**Constraints**
* `1 <= num <= 10^8`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-replacements](v1-try-all-replacements/README.md) | Try all replacements | `O(log num)` | `O(log num)` | [▶ animation](v1-try-all-replacements/animation/index.html) |
| [v2-choose-the-best-digit-directly](v2-choose-the-best-digit-directly/README.md) | Choose the best digit directly | `O(log num)` | `O(log num)` | [▶ animation](v2-choose-the-best-digit-directly/animation/index.html) |
