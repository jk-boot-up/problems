# 2226. Maximum Candies Allocated to K Children

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-candies-allocated-to-k-children/)

## Problem

Piles of candies may be divided but not merged. Give each of `k` children the same number of candies, each from a single pile. Return the largest possible number per child.

**Example**
```
[5,8,6], k = 3 → 5
[2,5], k = 11  → 0
```

**Constraints**
* `1 <= candies.length <= 10^5`, `1 <= k <= 10^12`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-every-share](v1-try-every-share/README.md) | Try every share | `O(n · V)` | `O(1)` | [▶ animation](v1-try-every-share/animation/index.html) |
| [v2-search-the-share](v2-search-the-share/README.md) | Search the share | `O(n log V)` | `O(1)` | [▶ animation](v2-search-the-share/animation/index.html) |
