# 841. Keys and Rooms

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph General &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/keys-and-rooms/)

## Problem

There are `n` locked rooms except room 0. `rooms[i]` lists the keys found in room `i`. Return `true` if you can visit every room.

**Example**
```
[[1],[2],[3],[]]        → true
[[1,3],[3,0,1],[2],[0]] → false
```

**Constraints**
* `2 <= n <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-open-doors-until-nothing-changes](v1-open-doors-until-nothing-changes/README.md) | Open doors until nothing changes | `O(n · (n + k))` | `O(n)` | [▶ animation](v1-open-doors-until-nothing-changes/animation/index.html) |
| [v2-dfs-from-room-0](v2-dfs-from-room-0/README.md) | DFS from room 0 | `O(n + k)` | `O(n)` | [▶ animation](v2-dfs-from-room-0/animation/index.html) |
