# 2843. Count Symmetric Integers

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-symmetric-integers/)

## Problem

A number with `2n` digits is symmetric if the sum of its first `n` digits equals the sum of its last `n` digits. Return how many symmetric numbers lie in `[low, high]`.

**Example**
```
1 to 100     → 9   (11, 22, …, 99)
1200 to 1230 → 4   (1203, 1212, 1221, 1230)
```

**Constraints**
* `1 <= low <= high <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-test-every-number](v1-test-every-number/README.md) | Test every number | `O(V)` | `O(1)` | [▶ animation](v1-test-every-number/animation/index.html) |
| [v2-count-up-to-a-limit](v2-count-up-to-a-limit/README.md) | Count up to a limit | `O(√V)` | `O(1)` | [▶ animation](v2-count-up-to-a-limit/animation/index.html) |
