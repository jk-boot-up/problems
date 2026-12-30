# 1491. Average Salary Excluding the Minimum and Maximum Salary

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/average-salary-excluding-the-minimum-and-maximum-salary/)

## Problem

Given unique salaries, return the average excluding the minimum and the maximum salary.

**Example**
```
[4000,3000,1000,2000] → 2500.0
[1000,2000,3000]      → 2000.0
```

**Constraints**
* `3 <= salary.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-first](v1-sort-first/README.md) | Sort first | `O(n log n)` | `O(1)` | [▶ animation](v1-sort-first/animation/index.html) |
| [v2-single-pass](v2-single-pass/README.md) | Single pass | `O(n)` | `O(1)` | [▶ animation](v2-single-pass/animation/index.html) |
