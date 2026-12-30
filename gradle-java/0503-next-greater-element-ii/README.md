# 503. Next Greater Element II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/next-greater-element-ii/)

## Problem

`nums` is **circular**. For each element, return the first greater value found by moving right (wrapping around), or `-1`.

**Example**
```
[1,2,1] → [2,-1,2],   [1,2,3,4,3] → [2,3,4,-1,4]
```

**Constraints**
* `1 <= n <= 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-walk-around-for-each-number](v1-walk-around-for-each-number/README.md) | Walk around for each number | `O(n²)` | `O(1)` | [▶ animation](v1-walk-around-for-each-number/animation/index.html) |
| [v2-monotonic-stack-over-two-passes](v2-monotonic-stack-over-two-passes/README.md) | Monotonic stack over two passes | `O(n)` | `O(n)` | [▶ animation](v2-monotonic-stack-over-two-passes/animation/index.html) |
