# 2466. Count Ways To Build Good Strings

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-ways-to-build-good-strings/)

## Problem

Start with an empty string and repeatedly append either `zero` characters `0` or `one` characters `1`. Return how many different strings of length between `low` and `high` can be built, modulo `10^9 + 7`.

**Example**
```
low = 3, high = 3, zero = 1, one = 1 → 8
low = 2, high = 3, zero = 1, one = 2 → 5
```

**Constraints**
* `1 <= low <= high <= 10^5`, `1 <= zero, one <= low`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-build-every-string](v1-build-every-string/README.md) | Build every string | `O(2^high)` | `O(high)` | [▶ animation](v1-build-every-string/animation/index.html) |
| [v2-dp-over-the-length](v2-dp-over-the-length/README.md) | DP over the length | `O(high)` | `O(high)` | [▶ animation](v2-dp-over-the-length/animation/index.html) |
