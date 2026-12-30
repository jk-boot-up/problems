# 761. Special Binary String

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Recursion &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/special-binary-string/)

## Problem

A binary string is **special** if it has as many 0s as 1s and every prefix has at least as many 1s as 0s. In one move you may swap two neighbouring non-empty special substrings. Return the largest string
(alphabetically) you can reach.

**Example**
```
"11011000" → "11100100"
"10"       → "10"
```

**Constraints**
* `1 <= s.length <= 50`, `s` is special

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-explore-all-swaps](v1-explore-all-swaps/README.md) | Explore all swaps | `O(C(n) · n⁴)` | `O(C(n) · n)` | [▶ animation](v1-explore-all-swaps/animation/index.html) |
| [v2-recursively-sort-the-blocks](v2-recursively-sort-the-blocks/README.md) | Recursively sort the blocks | `O(n²)` | `O(n²)` | [▶ animation](v2-recursively-sort-the-blocks/animation/index.html) |
