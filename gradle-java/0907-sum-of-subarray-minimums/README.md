# 907. Sum of Subarray Minimums

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-subarray-minimums/)

## Problem

Return the sum of `min(b)` over every contiguous subarray `b` of `arr`, modulo `10^9 + 7`.

**Example**
```
[3,1,2,4]        → 17   (3+1+2+4 + 1+1+2 + 1+1 + 1)
[11,81,94,43,3]  → 444
```

**Constraints**
* `1 <= arr.length, arr[i] <= 3 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-running-minimum-from-every-start](v1-running-minimum-from-every-start/README.md) | Running minimum from every start | `O(n²)` | `O(1)` | [▶ animation](v1-running-minimum-from-every-start/animation/index.html) |
| [v2-monotonic-stack-of-contributions](v2-monotonic-stack-of-contributions/README.md) | Monotonic stack of contributions | `O(n)` | `O(n)` | [▶ animation](v2-monotonic-stack-of-contributions/animation/index.html) |
