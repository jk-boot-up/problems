# 2791. Count Paths That Can Form a Palindrome in a Tree

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-paths-that-can-form-a-palindrome-in-a-tree/)

## Problem

A tree is given by `parent`; `s[i]` is the letter on the edge from `i` to its parent. Return the number of pairs `u < v` for which the letters on the path between them can be rearranged into a palindrome.

**Example**
```
parent = [-1,0,0,1,1,2], s = "acaabc" → 8
parent = [-1,0,0,0,0], s = "aaaaa"    → 10
```

**Constraints**
* `1 <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-all-pairs-of-masks](v1-compare-all-pairs-of-masks/README.md) | Compare all pairs of masks | `O(n²)` | `O(n)` | [▶ animation](v1-compare-all-pairs-of-masks/animation/index.html) |
| [v2-letter-parity-from-the-root](v2-letter-parity-from-the-root/README.md) | Letter parity from the root | `O(26 · n)` | `O(n)` | [▶ animation](v2-letter-parity-from-the-root/animation/index.html) |
