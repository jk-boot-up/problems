# 935. Knight Dialer

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/knight-dialer/)

## Problem

A chess knight stands on a digit of a phone pad (rows `123`, `456`, `789`, `*0#`) and makes `n - 1` jumps, always landing on digits. Return how many different numbers of length `n` it can dial, modulo `10^9 + 7`.

**Example**
```
n = 1    → 10
n = 2    → 20
n = 3131 → 136006598
```

**Constraints**
* `1 <= n <= 5000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-memoized-recursion](v1-memoized-recursion/README.md) | Memoized recursion | `O(n)` | `O(n)` | [▶ animation](v1-memoized-recursion/animation/index.html) |
| [v2-count-per-digit-step-by-step](v2-count-per-digit-step-by-step/README.md) | Count per digit, step by step | `O(n)` | `O(1)` | [▶ animation](v2-count-per-digit-step-by-step/animation/index.html) |
