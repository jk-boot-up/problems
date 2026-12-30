# 1760. Minimum Limit of Balls in a Bag

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-limit-of-balls-in-a-bag/)

## Problem

One operation divides a bag of balls into two non-empty bags. With at most `maxOperations`, return the smallest possible size of the largest bag.

**Example**
```
[9], maxOperations = 2       → 3
[2,4,8,2], maxOperations = 4 → 2
```

**Constraints**
* `1 <= nums.length <= 10^5`, values up to `10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-split-the-bag-with-the-largest-parts](v1-split-the-bag-with-the-largest-parts/README.md) | Split the bag with the largest parts | `O((n + k) log n)` | `O(n)` | [▶ animation](v1-split-the-bag-with-the-largest-parts/animation/index.html) |
| [v2-search-the-largest-bag-size](v2-search-the-largest-bag-size/README.md) | Search the largest bag size | `O(n log V)` | `O(1)` | [▶ animation](v2-search-the-largest-bag-size/animation/index.html) |
