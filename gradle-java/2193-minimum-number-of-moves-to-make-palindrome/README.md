# 2193. Minimum Number of Moves to Make Palindrome

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Fenwick Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-moves-to-make-palindrome/)

## Problem

In one move, two neighbouring characters are swapped. Return the fewest moves that turn `s` into a palindrome (always possible).

**Example**
```
"aabb"   → 2
"letelt" → 2
```

**Constraints**
* `1 <= s.length <= 2000`, lowercase letters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-really-swap](v1-really-swap/README.md) | Really swap | `O(n²)` | `O(n)` | [▶ animation](v1-really-swap/animation/index.html) |
| [v2-target-positions-and-inversions](v2-target-positions-and-inversions/README.md) | Target positions and inversions | `O(n log n)` | `O(n)` | [▶ animation](v2-target-positions-and-inversions/animation/index.html) |
