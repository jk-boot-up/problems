# 22. Generate Parentheses

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/generate-parentheses/)

## Problem

Given `n` pairs of parentheses, generate all combinations of **well-formed** parentheses.

**Example**
```
Input:  n = 3
Output: ["((()))","(()())","(())()","()(())","()()()"]
```

**Constraints**
* `1 <= n <= 8`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-generate-everything-and-test](v1-generate-everything-and-test/README.md) | Generate everything and test | `O(4ⁿ · n)` | `O(n)` | [▶ animation](v1-generate-everything-and-test/animation/index.html) |
| [v2-backtracking-with-open-close-counts](v2-backtracking-with-open-close-counts/README.md) | Backtracking with open/close counts | `O(4ⁿ / √n)` | `O(n)` | [▶ animation](v2-backtracking-with-open-close-counts/animation/index.html) |
