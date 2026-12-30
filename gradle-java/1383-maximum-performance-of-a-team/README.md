# 1383. Maximum Performance of a Team

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-performance-of-a-team/)

## Problem

Choose at most `k` of `n` engineers. The performance is the sum of their speeds times the lowest efficiency among them. Return the largest performance modulo `10^9 + 7`.

**Example**
```
speed = [2,10,3,1,5,8], efficiency = [5,4,3,9,7,2]
k = 2 → 60   (speeds 10 and 5, efficiency 4)
k = 3 → 68
```

**Constraints**
* `1 <= k <= n <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-collect-candidates-per-minimum](v1-collect-candidates-per-minimum/README.md) | Collect candidates per minimum | `O(n² log n)` | `O(n)` | [▶ animation](v1-collect-candidates-per-minimum/animation/index.html) |
| [v2-fix-the-lowest-efficiency](v2-fix-the-lowest-efficiency/README.md) | Fix the lowest efficiency | `O(n log n)` | `O(n)` | [▶ animation](v2-fix-the-lowest-efficiency/animation/index.html) |
