# 402. Remove K Digits

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-k-digits/)

## Problem

Given a non-negative integer as a string `num` and an integer `k`, remove `k` digits so the remaining number is as small as possible.
Return it without leading zeros (`"0"` if nothing is left).

**Example**
```
num = "1432219", k = 3 → "1219"
num = "10200",   k = 1 → "200"
num = "10",      k = 2 → "0"
```

**Constraints**
* `1 <= k <= num.length <= 10^5`; `num` has no leading zeros except `"0"` itself

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-remove-one-digit-at-a-time](v1-remove-one-digit-at-a-time/README.md) | Remove one digit at a time | `O(k · n)` | `O(n)` | [▶ animation](v1-remove-one-digit-at-a-time/animation/index.html) |
| [v2-monotonic-increasing-stack](v2-monotonic-increasing-stack/README.md) | Monotonic increasing stack | `O(n)` | `O(n)` | [▶ animation](v2-monotonic-increasing-stack/animation/index.html) |
