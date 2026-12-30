# 781. Rabbits in Forest

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rabbits-in-forest/)

## Problem

Each asked rabbit tells how many other rabbits have its colour. Given the `answers`, return the smallest possible number of rabbits in the forest.

**Example**
```
[1,1,2]    → 5
[10,10,10] → 11
```

**Constraints**
* `1 <= answers.length <= 1000`, `0 <= answers[i] < 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-and-cut-into-groups](v1-sort-and-cut-into-groups/README.md) | Sort and cut into groups | `O(n log n)` | `O(1)` | [▶ animation](v1-sort-and-cut-into-groups/animation/index.html) |
| [v2-groups-of-equal-answers](v2-groups-of-equal-answers/README.md) | Groups of equal answers | `O(n)` | `O(n)` | [▶ animation](v2-groups-of-equal-answers/animation/index.html) |
