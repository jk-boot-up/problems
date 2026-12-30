# 319. Bulb Switcher

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/bulb-switcher/)

## Problem

There are `n` bulbs, all off. In round `i` (for `i = 1..n`) you toggle every `i`-th bulb. Return how many bulbs are on after `n` rounds.

**Example**
```
n = 3 → 1
n = 0 → 0
n = 1 → 1
```

**Constraints**
* `0 <= n <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-the-squares-one-by-one](v1-count-the-squares-one-by-one/README.md) | Count the squares one by one | `O(√n)` | `O(1)` | [▶ animation](v1-count-the-squares-one-by-one/animation/index.html) |
| [v2-count-perfect-squares](v2-count-perfect-squares/README.md) | Count perfect squares | `O(1)` | `O(1)` | [▶ animation](v2-count-perfect-squares/animation/index.html) |
