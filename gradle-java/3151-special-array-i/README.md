# 3151. Special Array I

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/special-array-i/)

## Problem

An array is special if, of any two neighbours, one is even and the other odd. Return whether `nums` is special.

**Example**
```
[1]       → true
[2,1,4]   → true
[4,3,1,6] → false
```

**Constraints**
* `1 <= nums.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-compare-with-the-expected-pattern](v1-compare-with-the-expected-pattern/README.md) | Compare with the expected pattern | `O(n)` | `O(1)` | [▶ animation](v1-compare-with-the-expected-pattern/animation/index.html) |
| [v2-compare-neighbouring-parities](v2-compare-neighbouring-parities/README.md) | Compare neighbouring parities | `O(n)` | `O(1)` | [▶ animation](v2-compare-neighbouring-parities/animation/index.html) |
