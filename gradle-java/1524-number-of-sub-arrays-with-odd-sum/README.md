# 1524. Number of Sub-arrays With Odd Sum

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-sub-arrays-with-odd-sum/)

## Problem

Return the number of subarrays with an odd sum, modulo `10^9 + 7`.

**Example**
```
[1,3,5]         → 4
[2,4,6]         → 0
[1,2,3,4,5,6,7] → 16
```

**Constraints**
* `1 <= arr.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-add-up-from-each-start](v1-add-up-from-each-start/README.md) | Add up from each start | `O(n²)` | `O(1)` | [▶ animation](v1-add-up-from-each-start/animation/index.html) |
| [v2-count-prefix-parities](v2-count-prefix-parities/README.md) | Count prefix parities | `O(n)` | `O(1)` | [▶ animation](v2-count-prefix-parities/animation/index.html) |
