# 2571. Minimum Operations to Reduce an Integer to 0

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-operations-to-reduce-an-integer-to-0/)

## Problem

In one operation, add or subtract a power of 2. Return the fewest operations that turn `n` into 0.

**Example**
```
39 → 3   (39 + 1 = 40, − 8 = 32, − 32 = 0)
54 → 3
```

**Constraints**
* `1 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-both-operations](v1-try-both-operations/README.md) | Try both operations | `O(n)` | `O(log n)` | [▶ animation](v1-try-both-operations/animation/index.html) |
| [v2-greedy-on-the-last-two-bits](v2-greedy-on-the-last-two-bits/README.md) | Greedy on the last two bits | `O(log n)` | `O(1)` | [▶ animation](v2-greedy-on-the-last-two-bits/animation/index.html) |
| [v3-bits-of-n-xor-3n](v3-bits-of-n-xor-3n/README.md) | Bits of n xor 3n | `O(1)` | `O(1)` | [▶ animation](v3-bits-of-n-xor-3n/animation/index.html) |
