# 565. Array Nesting

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/array-nesting/)

## Problem

`nums` is a permutation of `0..n-1`. Starting at `k`, build `s[k] = {nums[k], nums[nums[k]], …}` until a value repeats. Return the size of
the largest `s[k]`.

**Example**
```
[5,4,0,3,1,6,2] → 4   (0 → 5 → 6 → 2 → 0)
[0,1,2]         → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-walk-from-every-start](v1-walk-from-every-start/README.md) | Walk from every start | `O(n²)` | `O(1)` | [▶ animation](v1-walk-from-every-start/animation/index.html) |
| [v2-walk-each-cycle-once](v2-walk-each-cycle-once/README.md) | Walk each cycle once | `O(n)` | `O(n)` | [▶ animation](v2-walk-each-cycle-once/animation/index.html) |
