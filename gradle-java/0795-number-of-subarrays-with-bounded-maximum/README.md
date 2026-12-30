# 795. Number of Subarrays with Bounded Maximum

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-subarrays-with-bounded-maximum/)

## Problem

Return the number of non-empty subarrays whose maximum lies in `[left, right]`.

**Example**
```
[2,1,4,3], left = 2, right = 3   → 3
[2,9,2,5,6], left = 2, right = 8 → 7
```

**Constraints**
* up to `10^5` numbers up to `10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-all-subarrays](v1-all-subarrays/README.md) | All subarrays | `O(n²)` | `O(1)` | [▶ animation](v1-all-subarrays/animation/index.html) |
| [v2-difference-of-two-counts](v2-difference-of-two-counts/README.md) | Difference of two counts | `O(n)` | `O(1)` | [▶ animation](v2-difference-of-two-counts/animation/index.html) |
| [v3-two-positions-decide](v3-two-positions-decide/README.md) | Two positions decide | `O(n)` | `O(1)` | [▶ animation](v3-two-positions-decide/animation/index.html) |
