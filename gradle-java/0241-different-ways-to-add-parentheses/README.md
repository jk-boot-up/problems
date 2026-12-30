# 241. Different Ways to Add Parentheses

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Divide & Conquer &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/different-ways-to-add-parentheses/)

## Problem

An expression consists of numbers and the operators `+`, `-`, `*`. Return the results of all possible ways to set parentheses, in any order.

**Example**
```
"2-1-1"   → [0,2]
"2*3-4*5" → [-34,-14,-10,-10,10]
```

**Constraints**
* up to `20` characters

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-cut-the-text-at-every-operator](v1-cut-the-text-at-every-operator/README.md) | Cut the text at every operator | `O(4^n)` | `O(4^n / √n)` | [▶ animation](v1-cut-the-text-at-every-operator/animation/index.html) |
| [v2-results-of-every-part](v2-results-of-every-part/README.md) | Results of every part | `O(4^n / √n)` | `O(4^n / √n)` | [▶ animation](v2-results-of-every-part/animation/index.html) |
