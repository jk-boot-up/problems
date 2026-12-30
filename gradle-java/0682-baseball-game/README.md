# 682. Baseball Game

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/baseball-game/)

## Problem

Process operations: an integer records that score; `"+"` records the sum of the previous two scores; `"D"` records double the previous score;
`"C"` removes the previous score. Return the sum of the remaining scores.

**Example**
```
["5","2","C","D","+"] → 30,   ["5","-2","4","C","D","9","+","+"] → 27
```

**Constraints**
* `1 <= operations.length <= 1000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-score-stack](v1-score-stack/README.md) | Score stack | `O(n)` | `O(n)` | [▶ animation](v1-score-stack/animation/index.html) |
| [v2-array-with-a-pointer](v2-array-with-a-pointer/README.md) | Array with a pointer | `O(n)` | `O(n)` | [▶ animation](v2-array-with-a-pointer/animation/index.html) |
