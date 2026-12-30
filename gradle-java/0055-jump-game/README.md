# 55. Jump Game

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Array / String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/jump-game/)

## Problem

You start at index `0` of `nums`. Each `nums[i]` is the **maximum** jump length from position `i`.
Return `true` if you can reach the last index, otherwise `false`.

**Example 1**
```
Input:  nums = [2,3,1,1,4]
Output: true   (0 → 1 → 4)
```

**Example 2**
```
Input:  nums = [3,2,1,0,4]
Output: false  (every path gets stuck at index 3)
```

**Constraints**
* `1 <= nums.length <= 10^4`
* `0 <= nums[i] <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-mark-all-reachable-places](v1-mark-all-reachable-places/README.md) | Mark all reachable places | `O(n²)` | `O(n)` | [▶ animation](v1-mark-all-reachable-places/animation/index.html) |
| [v2-greedy-reach](v2-greedy-reach/README.md) | Greedy reach | `O(n)` | `O(1)` | [▶ animation](v2-greedy-reach/animation/index.html) |
