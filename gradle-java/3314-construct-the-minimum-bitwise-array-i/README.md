# 3314. Construct the Minimum Bitwise Array I

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/construct-the-minimum-bitwise-array-i/)

## Problem

For each prime `p` in `nums`, find the smallest `x` with `x OR (x + 1) == p`, or -1 if there is none.

**Example**
```
[2,3,5,7]  → [-1,1,4,3]
[11,13,31] → [9,12,15]
```

**Constraints**
* up to `100` primes up to `1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-smaller-numbers](v1-try-all-smaller-numbers/README.md) | Try all smaller numbers | `O(n · V)` | `O(1)` | [▶ animation](v1-try-all-smaller-numbers/animation/index.html) |
| [v2-clear-one-bit](v2-clear-one-bit/README.md) | Clear one bit | `O(n)` | `O(1)` | [▶ animation](v2-clear-one-bit/animation/index.html) |
