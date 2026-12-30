# 1472. Design Browser History

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-browser-history/)

## Problem

A browser starts on `homepage`. `visit(url)` opens a page and clears the forward history. `back(steps)` and `forward(steps)` move as far as possible up to `steps` and return the current page.

**Example**
```
visit google, facebook, youtube; back(1) → facebook, back(1) → google
forward(1) → facebook; visit linkedin; forward(2) → linkedin
back(2) → google, back(7) → leetcode
```

**Constraints**
* up to `5000` calls, `1 <= steps <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-two-stacks](v1-two-stacks/README.md) | Two stacks | `O(steps)` | `O(n)` | [▶ animation](v1-two-stacks/animation/index.html) |
| [v2-array-with-two-bounds](v2-array-with-two-bounds/README.md) | Array with two bounds | `O(1)` | `O(n)` | [▶ animation](v2-array-with-two-bounds/animation/index.html) |
