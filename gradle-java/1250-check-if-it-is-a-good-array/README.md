# 1250. Check If It Is a Good Array

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Number Theory &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/check-if-it-is-a-good-array/)

## Problem

Multiply some of the numbers by any integers (also negative ones) and add them. Return whether the sum 1 is possible.

**Example**
```
[12,5,7,23] → true   (5 · 3 + 7 · (−2))
[29,6,10]   → true
[3,6]       → false
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-search-a-common-divisor](v1-search-a-common-divisor/README.md) | Search a common divisor | `O(√V + n · D)` | `O(1)` | [▶ animation](v1-search-a-common-divisor/animation/index.html) |
| [v2-greatest-common-divisor](v2-greatest-common-divisor/README.md) | Greatest common divisor | `O(n + log V)` | `O(1)` | [▶ animation](v2-greatest-common-divisor/animation/index.html) |
