# 3234. Count the Number of Substrings With Dominant Ones

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Enumeration &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-the-number-of-substrings-with-dominant-ones/)

## Problem

A binary string has dominant ones if its number of ones is at least the square of its number of zeros. Return how many substrings have dominant ones.

**Example**
```
"00011"  → 5
"101101" → 16
```

**Constraints**
* `1 <= s.length <= 4 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-every-substring](v1-count-every-substring/README.md) | Count every substring | `O(n²)` | `O(1)` | [▶ animation](v1-count-every-substring/animation/index.html) |
| [v2-jump-from-zero-to-zero](v2-jump-from-zero-to-zero/README.md) | Jump from zero to zero | `O(n · √n)` | `O(n)` | [▶ animation](v2-jump-from-zero-to-zero/animation/index.html) |
