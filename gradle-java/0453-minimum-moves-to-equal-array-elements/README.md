# 453. Minimum Moves to Equal Array Elements

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-moves-to-equal-array-elements/)

## Problem

In one move, increase `n - 1` elements of `nums` by 1. Return the minimum number of moves until all elements are equal.

**Example**
```
[1,2,3] → 3
[1,1,1] → 0
```

**Constraints**
* `1 <= n <= 10^5`, `-10^9 <= nums[i] <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-play-the-moves](v1-play-the-moves/README.md) | Play the moves | `O(n · M)` | `O(1)` | [▶ animation](v1-play-the-moves/animation/index.html) |
| [v2-sort-and-add-differences](v2-sort-and-add-differences/README.md) | Sort and add differences | `O(n log n)` | `O(1)` | [▶ animation](v2-sort-and-add-differences/animation/index.html) |
| [v3-lower-one-instead-of-raising-the-rest](v3-lower-one-instead-of-raising-the-rest/README.md) | Lower one instead of raising the rest | `O(n)` | `O(1)` | [▶ animation](v3-lower-one-instead-of-raising-the-rest/animation/index.html) |
