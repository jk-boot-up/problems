# 86. Partition List

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/partition-list/)

## Problem

Given the head of a linked list and a value `x`, rearrange it so that all nodes **less than** `x` come before nodes greater than or
equal to `x`. Keep the original relative order inside each part.

**Example 1**
```
Input:  1 → 4 → 3 → 2 → 5 → 2, x = 3
Output: 1 → 2 → 2 → 4 → 3 → 5
```

**Example 2**
```
Input:  2 → 1, x = 2
Output: 1 → 2
```

**Constraints**
* `0 <= n <= 200`; `-100 <= Node.val <= 100`; `-200 <= x <= 200`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-collect-the-values](v1-collect-the-values/README.md) | Collect the values | `O(n)` | `O(n)` | [▶ animation](v1-collect-the-values/animation/index.html) |
| [v2-two-chains](v2-two-chains/README.md) | Two chains | `O(n)` | `O(1)` | [▶ animation](v2-two-chains/animation/index.html) |
