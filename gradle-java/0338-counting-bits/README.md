# 338. Counting Bits

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/counting-bits/)

## Problem

For every `i` in `0..n`, return the number of `1` bits in its binary representation.

**Example**
```
n = 5 → [0,1,1,2,1,2]
```

**Constraints**
* `0 <= n <= 10^5`

**Follow-up:** O(n) without a built-in bit count.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-each-number-alone](v1-count-each-number-alone/README.md) | Count each number alone | `O(n log n)` | `O(1)` | [▶ animation](v1-count-each-number-alone/animation/index.html) |
| [v2-dp-on-i-1](v2-dp-on-i-1/README.md) | DP on i >> 1 | `O(n)` | `O(1)` | [▶ animation](v2-dp-on-i-1/animation/index.html) |
