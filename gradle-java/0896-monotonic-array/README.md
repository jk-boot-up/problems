# 896. Monotonic Array

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/monotonic-array/)

## Problem

Return whether `nums` never falls or never rises.

**Example**
```
[1,2,2,3] → true
[6,5,4,4] → true
[1,3,2]   → false
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-with-the-overall-direction](v1-compare-with-the-overall-direction/README.md) | Compare with the overall direction | `O(n)` | `O(1)` | [▶ animation](v1-compare-with-the-overall-direction/animation/index.html) |
| [v2-rule-out-both-directions](v2-rule-out-both-directions/README.md) | Rule out both directions | `O(n)` | `O(1)` | [▶ animation](v2-rule-out-both-directions/animation/index.html) |
