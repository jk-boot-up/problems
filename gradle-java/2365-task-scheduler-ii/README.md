# 2365. Task Scheduler II

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/task-scheduler-ii/)

## Problem

Complete the tasks in the given order, one per day. After a task, at least `space` days must pass before the next one of the same type. Return the smallest number of days.

**Example**
```
tasks = [1,2,1,2,3,1], space = 3 → 9
tasks = [5,8,8,5], space = 2     → 6
```

**Constraints**
* `1 <= tasks.length <= 10^5`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-look-back-at-recent-tasks](v1-look-back-at-recent-tasks/README.md) | Look back at recent tasks | `O(n · space)` | `O(n)` | [▶ animation](v1-look-back-at-recent-tasks/animation/index.html) |
| [v2-remember-the-last-day-of-each-type](v2-remember-the-last-day-of-each-type/README.md) | Remember the last day of each type | `O(n)` | `O(n)` | [▶ animation](v2-remember-the-last-day-of-each-type/animation/index.html) |
