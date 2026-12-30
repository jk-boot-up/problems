# 1021. Remove Outermost Parentheses

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-outermost-parentheses/)

## Problem

A valid parentheses string is a chain of primitive parts, which cannot be split any further. Remove the outer pair of each primitive part.

**Example**
```
"(()())(())" → "()()()"
"()()"       → ""
```

**Constraints**
* `1 <= s.length <= 10^5`, `s` is valid

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-cut-out-primitive-parts](v1-cut-out-primitive-parts/README.md) | Cut out primitive parts | `O(n)` | `O(n)` | [▶ animation](v1-cut-out-primitive-parts/animation/index.html) |
| [v2-depth-counter](v2-depth-counter/README.md) | Depth counter | `O(n)` | `O(n)` | [▶ animation](v2-depth-counter/animation/index.html) |
