# 1882. Process Tasks Using Servers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/process-tasks-using-servers/)

## Problem

Task `j` arrives at second `j` and takes `tasks[j]` seconds. The first waiting task goes to the free server with the smallest weight (then the smallest index); if none is free, it waits. Return the server for each task.

**Example**
```
servers = [3,3,2], tasks = [1,2,3,2,1,2]       → [2,2,0,2,1,2]
servers = [5,1,4,3,2], tasks = [2,1,2,4,5,2,1] → [1,4,1,4,1,3,2]
```

**Constraints**
* up to `2 * 10^5` servers and tasks

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-look-at-all-servers](v1-look-at-all-servers/README.md) | Look at all servers | `O(n · m)` | `O(n)` | [▶ animation](v1-look-at-all-servers/animation/index.html) |
| [v2-two-heaps](v2-two-heaps/README.md) | Two heaps | `O((n + m) log n)` | `O(n)` | [▶ animation](v2-two-heaps/animation/index.html) |
