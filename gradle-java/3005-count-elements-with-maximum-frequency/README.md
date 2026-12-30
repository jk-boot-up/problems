# 3005. Count Elements With Maximum Frequency

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-elements-with-maximum-frequency/)

## Problem

Return the sum of the frequencies of all values that have the highest frequency in `nums`.

**Example**
```
[1,2,2,3,1,4] → 4   (1 and 2 occur twice each)
[1,2,3,4,5]   → 5
```

**Constraints**
* `1 <= nums.length <= 100`, `1 <= nums[i] <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-count-first-then-add](v1-count-first-then-add/README.md) | Count first, then add | `O(n)` | `O(n)` | [▶ animation](v1-count-first-then-add/animation/index.html) |
| [v2-update-the-total-while-counting](v2-update-the-total-while-counting/README.md) | Update the total while counting | `O(n)` | `O(1)` | [▶ animation](v2-update-the-total-while-counting/animation/index.html) |
