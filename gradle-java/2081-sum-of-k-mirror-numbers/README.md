# 2081. Sum of k-Mirror Numbers

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Enumeration &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-k-mirror-numbers/)

## Problem

A `k`-mirror number is a palindrome both in base 10 and in base `k`. Return the sum of the `n` smallest ones.

**Example**
```
k = 2, n = 5  → 25   (1, 3, 5, 7, 9)
k = 3, n = 7  → 499  (1, 2, 4, 8, 121, 151, 212)
```

**Constraints**
* `2 <= k <= 9`, `1 <= n <= 30`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-every-number](v1-test-every-number/README.md) | Test every number | `O(V log V)` | `O(1)` | [▶ animation](v1-test-every-number/animation/index.html) |
| [v2-generate-decimal-palindromes](v2-generate-decimal-palindromes/README.md) | Generate decimal palindromes | `O(√V · log V)` | `O(1)` | [▶ animation](v2-generate-decimal-palindromes/animation/index.html) |
