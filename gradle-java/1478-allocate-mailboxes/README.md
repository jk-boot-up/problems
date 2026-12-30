# 1478. Allocate Mailboxes

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/allocate-mailboxes/)

## Problem

Place `k` mailboxes along a street with the given houses. Return the smallest possible sum of the distances from each house to its nearest mailbox.

**Example**
```
[1,4,8,10,20], k = 3  → 5
[2,3,5,12,18], k = 2  → 9
```

**Constraints**
* `1 <= k <= n <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-try-all-groups](v1-try-all-groups/README.md) | Try all groups | `O(n · 2^n)` | `O(n)` | [▶ animation](v1-try-all-groups/animation/index.html) |
| [v2-groups-of-neighbouring-houses](v2-groups-of-neighbouring-houses/README.md) | Groups of neighbouring houses | `O(k · n²)` | `O(n²)` | [▶ animation](v2-groups-of-neighbouring-houses/animation/index.html) |
