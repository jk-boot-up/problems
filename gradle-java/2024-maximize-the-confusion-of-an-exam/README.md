# 2024. Maximize the Confusion of an Exam

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximize-the-confusion-of-an-exam/)

## Problem

`answerKey` consists of `T` and `F`. Change at most `k` answers and return the greatest possible number of equal answers in a row.

**Example**
```
"TTFF", k = 2     → 4
"TFFT", k = 1     → 3
"TTFTTFTT", k = 1 → 5
```

**Constraints**
* `1 <= k <= n <= 5 * 10^4`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-extend-from-each-start](v1-extend-from-each-start/README.md) | Extend from each start | `O(n²)` | `O(1)` | [▶ animation](v1-extend-from-each-start/animation/index.html) |
| [v2-a-window-with-few-changes](v2-a-window-with-few-changes/README.md) | A window with few changes | `O(n)` | `O(1)` | [▶ animation](v2-a-window-with-few-changes/animation/index.html) |
