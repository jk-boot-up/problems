# 855. Exam Room

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/exam-room/)

## Problem

A room has seats `0` to `n - 1` in a row. `seat()` puts a student on the seat with the largest distance to the closest person (lowest number on ties; seat 0 if the room is empty) and returns it. `leave(p)` frees seat `p`.

**Example**
```
n = 10: seat() → 0, seat() → 9, seat() → 4, seat() → 2, leave(4), seat() → 5
```

**Constraints**
* `1 <= n <= 10^9`, up to `10^4` calls

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-scan-the-sorted-students](v1-scan-the-sorted-students/README.md) | Scan the sorted students | `O(s)` | `O(s)` | [▶ animation](v1-scan-the-sorted-students/animation/index.html) |
| [v2-gaps-in-a-sorted-set](v2-gaps-in-a-sorted-set/README.md) | Gaps in a sorted set | `O(log s)` | `O(s)` | [▶ animation](v2-gaps-in-a-sorted-set/animation/index.html) |
