# 437. Path Sum III

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/path-sum-iii/)

## Problem

Count the downward paths (from a node to one of its descendants, not necessarily root or leaf) whose values sum to `targetSum`.

**Example**
```
root = [10,5,-3,3,2,null,11,3,-2,null,1], targetSum = 8 → 3
```

**Constraints**
* `0 <= n <= 1000`; sums may need 64 bits.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-start-at-every-node](v1-start-at-every-node/README.md) | Start at every node | `O(n · h)` | `O(h)` | [▶ animation](v1-start-at-every-node/animation/index.html) |
| [v2-prefix-sums-on-the-path](v2-prefix-sums-on-the-path/README.md) | Prefix sums on the path | `O(n)` | `O(h)` | [▶ animation](v2-prefix-sums-on-the-path/animation/index.html) |
