# 3487. Maximum Unique Subarray Sum After Deletion

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-unique-subarray-sum-after-deletion/)

## Problem

Delete any numbers of the array, but not all. Then choose a subarray in which all values are different. Return its largest possible sum.

**Example**
```
[1,2,3,4,5]         → 15
[1,1,0,1,1]         → 1
[1,2,-1,-2,1,0,-1]  → 3
```

**Constraints**
* up to `100` numbers from `-100` to `100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-and-go-down](v1-sort-and-go-down/README.md) | Sort and go down | `O(n log n)` | `O(n)` | [▶ animation](v1-sort-and-go-down/animation/index.html) |
| [v2-sum-of-different-positive-numbers](v2-sum-of-different-positive-numbers/README.md) | Sum of different positive numbers | `O(n)` | `O(1)` | [▶ animation](v2-sum-of-different-positive-numbers/animation/index.html) |
