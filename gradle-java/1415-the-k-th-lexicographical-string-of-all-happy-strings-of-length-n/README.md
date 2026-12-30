# 1415. The k-th Lexicographical String of All Happy Strings of Length n

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/the-k-th-lexicographical-string-of-all-happy-strings-of-length-n/)

## Problem

A happy string consists only of `a`, `b`, `c` and never has two equal neighbours. Return the `k`-th one of length `n` in lexicographic order, or `""` if there are fewer.

**Example**
```
n = 1, k = 3 → "c"
n = 1, k = 4 → ""
n = 3, k = 9 → "cab"
```

**Constraints**
* `1 <= n <= 10`, `1 <= k <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-build-them-in-order](v1-build-them-in-order/README.md) | Build them in order | `O(n · 2^n)` | `O(n)` | [▶ animation](v1-build-them-in-order/animation/index.html) |
| [v2-compute-each-letter](v2-compute-each-letter/README.md) | Compute each letter | `O(n)` | `O(1)` | [▶ animation](v2-compute-each-letter/animation/index.html) |
