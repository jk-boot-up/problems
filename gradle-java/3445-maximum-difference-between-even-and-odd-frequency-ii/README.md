# 3445. Maximum Difference Between Even and Odd Frequency II

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-difference-between-even-and-odd-frequency-ii/)

## Problem

`s` consists of the digits 0 to 4. In a substring of length at least `k`, let `a` be a character with an odd frequency and `b` one with an even frequency greater than 0. Return the largest `freq[a] - freq[b]`.

**Example**
```
"12233", k = 4   → -1
"1122211", k = 3 → 1
"110", k = 3     → -1
```

**Constraints**
* up to `3 * 10^4` characters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-every-substring](v1-count-every-substring/README.md) | Count every substring | `O(5 · n²)` | `O(1)` | [▶ animation](v1-count-every-substring/animation/index.html) |
| [v2-best-prefix-per-parity](v2-best-prefix-per-parity/README.md) | Best prefix per parity | `O(20 · n)` | `O(1)` | [▶ animation](v2-best-prefix-per-parity/animation/index.html) |
