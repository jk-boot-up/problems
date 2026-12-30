# 769. Max Chunks To Make Sorted

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-chunks-to-make-sorted/)

## Problem

`arr` is a permutation of `0 … n - 1`. Divide it into as many chunks as possible so that sorting each chunk separately sorts the whole array. Return their number.

**Example**
```
[4,3,2,1,0] → 1
[1,0,2,3,4] → 4
```

**Constraints**
* `1 <= n <= 10`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-monotonic-stack-of-chunk-maxima](v1-monotonic-stack-of-chunk-maxima/README.md) | Monotonic stack of chunk maxima | `O(n)` | `O(n)` | [▶ animation](v1-monotonic-stack-of-chunk-maxima/animation/index.html) |
| [v2-maximum-equals-index](v2-maximum-equals-index/README.md) | Maximum equals index | `O(n)` | `O(1)` | [▶ animation](v2-maximum-equals-index/animation/index.html) |
