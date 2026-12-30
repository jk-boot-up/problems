# 2523. Closest Prime Numbers in Range

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Number Theory &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/closest-prime-numbers-in-range/)

## Problem

Return the two primes `num1 < num2` in `[left, right]` with the smallest difference; for ties, the pair with the smallest `num1`. If there are fewer than two primes, return `[-1,-1]`.

**Example**
```
left = 10, right = 19 → [11,13]
left = 4, right = 6   → [-1,-1]
```

**Constraints**
* `1 <= left <= right <= 10^6`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-each-number](v1-test-each-number/README.md) | Test each number | `O(L · √R)` | `O(1)` | [▶ animation](v1-test-each-number/animation/index.html) |
| [v2-sieve-of-eratosthenes](v2-sieve-of-eratosthenes/README.md) | Sieve of Eratosthenes | `O(R log log R)` | `O(R)` | [▶ animation](v2-sieve-of-eratosthenes/animation/index.html) |
