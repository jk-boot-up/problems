# 1041. Robot Bounded In Circle

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Simulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/robot-bounded-in-circle/)

## Problem

A robot starts at `(0, 0)` facing north. `G` moves one step, `L` and `R` turn by 90°. It repeats the `instructions` forever. Return whether it always stays within some circle.

**Example**
```
"GGLLGG" → true
"GG"     → false
"GL"     → true
```

**Constraints**
* `1 <= instructions.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-walk-four-rounds](v1-walk-four-rounds/README.md) | Walk four rounds | `O(n)` | `O(1)` | [▶ animation](v1-walk-four-rounds/animation/index.html) |
| [v2-one-round-is-enough](v2-one-round-is-enough/README.md) | One round is enough | `O(n)` | `O(1)` | [▶ animation](v2-one-round-is-enough/animation/index.html) |
