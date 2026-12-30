# 440. K-th Smallest in Lexicographical Order

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Trie &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/k-th-smallest-in-lexicographical-order/)

## Problem

Return the `k`-th smallest number from 1 to `n` when the numbers are ordered like words in a dictionary.

**Example**
```
n = 13, k = 2 → 10   (1, 10, 11, 12, 13, 2, 3, …)
n = 1, k = 1  → 1
```

**Constraints**
* `1 <= k <= n <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-one-number-after-another](v1-one-number-after-another/README.md) | One number after another | `O(k)` | `O(1)` | [▶ animation](v1-one-number-after-another/animation/index.html) |
| [v2-skip-whole-subtrees](v2-skip-whole-subtrees/README.md) | Skip whole subtrees | `O(log² n)` | `O(1)` | [▶ animation](v2-skip-whole-subtrees/animation/index.html) |
