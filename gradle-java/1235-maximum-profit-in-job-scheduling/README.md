# 1235. Maximum Profit in Job Scheduling

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-profit-in-job-scheduling/)

## Problem

Job `i` runs from `startTime[i]` to `endTime[i]` and pays `profit[i]`. Choose jobs that do not overlap (one may start exactly when another
ends) and return the maximum total profit.

**Example**
```
start = [1,2,3,3],   end = [3,4,5,6],    profit = [50,10,40,70]       → 120
start = [1,2,3,4,6], end = [3,5,10,6,9], profit = [20,20,100,70,60]   → 150
start = [1,1,1],     end = [2,3,4],      profit = [5,6,4]             → 6
```

**Constraints**
* `1 <= n <= 5 * 10^4`, `1 <= start < end <= 10^9`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-dp-scanning-earlier-jobs](v1-dp-scanning-earlier-jobs/README.md) | DP scanning earlier jobs | `O(n²)` | `O(n)` | [▶ animation](v1-dp-scanning-earlier-jobs/animation/index.html) |
| [v2-dp-with-binary-search](v2-dp-with-binary-search/README.md) | DP with binary search | `O(n log n)` | `O(n)` | [▶ animation](v2-dp-with-binary-search/animation/index.html) |
