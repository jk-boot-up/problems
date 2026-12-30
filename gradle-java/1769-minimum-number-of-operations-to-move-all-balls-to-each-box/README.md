# 1769. Minimum Number of Operations to Move All Balls to Each Box

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-operations-to-move-all-balls-to-each-box/)

## Problem

`boxes[i]` is `'1'` if box `i` holds a ball. One operation moves a ball to a neighbouring box. Return for each box how many operations bring all balls into it, always starting from the original state.

**Example**
```
"110"    → [1,1,3]
"001011" → [11,8,5,4,3,4]
```

**Constraints**
* `1 <= n <= 2000`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-add-up-all-distances](v1-add-up-all-distances/README.md) | Add up all distances | `O(n²)` | `O(1)` | [▶ animation](v1-add-up-all-distances/animation/index.html) |
| [v2-cost-grows-by-the-number-of-balls](v2-cost-grows-by-the-number-of-balls/README.md) | Cost grows by the number of balls | `O(n)` | `O(1)` | [▶ animation](v2-cost-grows-by-the-number-of-balls/animation/index.html) |
