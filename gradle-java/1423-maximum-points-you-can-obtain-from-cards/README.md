# 1423. Maximum Points You Can Obtain from Cards

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-points-you-can-obtain-from-cards/)

## Problem

Cards lie in a row. In each of exactly `k` steps you take one card from either end. Return the maximum total of `cardPoints` you can collect.

**Example**
```
[1,2,3,4,5,6,1],  k = 3 → 12
[2,2,2],          k = 2 → 4
[9,7,7,9,7,7,9],  k = 7 → 55
```

**Constraints**
* `1 <= k <= cardPoints.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-recursion-on-both-ends](v1-recursion-on-both-ends/README.md) | Recursion on both ends | `O(2^k)` | `O(k)` | [▶ animation](v1-recursion-on-both-ends/animation/index.html) |
| [v2-window-over-the-cards-you-leave](v2-window-over-the-cards-you-leave/README.md) | Window over the cards you leave | `O(k)` | `O(1)` | [▶ animation](v2-window-over-the-cards-you-leave/animation/index.html) |
