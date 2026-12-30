# 1723. Find Minimum Time to Finish All Jobs

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-minimum-time-to-finish-all-jobs/)

## Problem

Assign each job to exactly one of `k` workers. Return the smallest possible maximum working time of a worker.

**Example**
```
[3,2,3], k = 3     → 3
[1,2,4,7,8], k = 2 → 11   (1+2+8 and 4+7)
```

**Constraints**
* `1 <= k <= n <= 12`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-assign-job-by-job](v1-assign-job-by-job/README.md) | Assign job by job | `O(k^n)` | `O(n + k)` | [▶ animation](v1-assign-job-by-job/animation/index.html) |
| [v2-split-off-one-worker-s-jobs](v2-split-off-one-worker-s-jobs/README.md) | Split off one worker's jobs | `O(k · 3^n)` | `O(2^n)` | [▶ animation](v2-split-off-one-worker-s-jobs/animation/index.html) |
