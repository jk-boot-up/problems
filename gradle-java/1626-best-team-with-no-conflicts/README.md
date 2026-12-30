# 1626. Best Team With No Conflicts

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Fenwick Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/best-team-with-no-conflicts/)

## Problem

A team must not contain a younger player with a strictly higher score than an older one; equal ages never conflict. Return the largest total score of a team.

**Example**
```
scores = [1,3,5,10,15], ages = [1,2,3,4,5] → 34
scores = [4,5,6,5], ages = [2,1,2,1]       → 16
scores = [1,2,3,5], ages = [8,9,10,1]      → 6
```

**Constraints**
* up to `1000` players, scores up to `10^6`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-look-at-all-earlier-players](v1-look-at-all-earlier-players/README.md) | Look at all earlier players | `O(n²)` | `O(n)` | [▶ animation](v1-look-at-all-earlier-players/animation/index.html) |
| [v2-prefix-maxima-in-a-fenwick-tree](v2-prefix-maxima-in-a-fenwick-tree/README.md) | Prefix maxima in a Fenwick tree | `O(n log n)` | `O(n)` | [▶ animation](v2-prefix-maxima-in-a-fenwick-tree/animation/index.html) |
