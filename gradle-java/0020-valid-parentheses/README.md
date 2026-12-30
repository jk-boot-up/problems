# 20. Valid Parentheses

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/valid-parentheses/)

## Problem

Given a string `s` of the characters `()[]{}`, decide whether it is **valid**: every opening bracket is closed by the same type of
bracket, in the correct order, and every closing bracket has a matching opener.

**Example 1**
```
Input:  s = "()[]{}"
Output: true
```

**Example 2**
```
Input:  s = "(]"
Output: false
```

**Example 3**
```
Input:  s = "([])"
Output: true
```

**Constraints**
* `1 <= s.length <= 10^4`; only `()[]{}`.

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-remove-inner-pairs](v1-remove-inner-pairs/README.md) | Remove inner pairs | `O(n²)` | `O(n)` | [▶ animation](v1-remove-inner-pairs/animation/index.html) |
| [v2-stack-of-openers](v2-stack-of-openers/README.md) | Stack of openers | `O(n)` | `O(n)` | [▶ animation](v2-stack-of-openers/animation/index.html) |
