# 229. Majority Element II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/majority-element-ii/)

## Problem

Return all values that appear **more than ⌊n/3⌋ times** in `nums`, in any order.

**Example**
```
[3,2,3] → [3],   [1] → [1],   [1,2] → [1,2]
```

**Constraints**
* `1 <= nums.length <= 5 * 10^4`

**Follow-up:** O(n) time and O(1) space.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-all-numbers](v1-count-all-numbers/README.md) | Count all numbers | `O(n)` | `O(n)` | [▶ animation](v1-count-all-numbers/animation/index.html) |
| [v2-two-candidate-voting](v2-two-candidate-voting/README.md) | Two-candidate voting | `O(n)` | `O(1)` | [▶ animation](v2-two-candidate-voting/animation/index.html) |
