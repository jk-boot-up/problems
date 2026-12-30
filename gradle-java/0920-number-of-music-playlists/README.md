# 920. Number of Music Playlists

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-music-playlists/)

## Problem

Create a playlist of `goal` songs from `n` different ones so that each song is played at least once, and a song is repeated only after at least `k` other songs. Return the number of playlists modulo `10^9 + 7`.

**Example**
```
n = 3, goal = 3, k = 1 → 6
n = 2, goal = 3, k = 0 → 6
n = 2, goal = 3, k = 1 → 2   ([1,2,1], [2,1,2])
```

**Constraints**
* `0 <= k < n <= goal <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-inclusion-and-exclusion](v1-inclusion-and-exclusion/README.md) | Inclusion and exclusion | `O(n log goal)` | `O(n)` | [▶ animation](v1-inclusion-and-exclusion/animation/index.html) |
| [v2-dp-over-length-and-different-songs](v2-dp-over-length-and-different-songs/README.md) | DP over length and different songs | `O(goal · n)` | `O(n)` | [▶ animation](v2-dp-over-length-and-different-songs/animation/index.html) |
