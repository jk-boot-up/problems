# 1190. Reverse Substrings Between Each Pair of Parentheses

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-substrings-between-each-pair-of-parentheses/)

## Problem

Reverse the text in each pair of matching brackets, from the innermost outwards, and return the result without brackets.

**Example**
```
"(abcd)"        → "dcba"
"(u(love)i)"    → "iloveu"
"(ed(et(oc))el)" → "leetcode"
```

**Constraints**
* `1 <= s.length <= 2000`, brackets are balanced

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-reverse-with-a-stack-of-positions](v1-reverse-with-a-stack-of-positions/README.md) | Reverse with a stack of positions | `O(n²)` | `O(n)` | [▶ animation](v1-reverse-with-a-stack-of-positions/animation/index.html) |
| [v2-walk-through-the-brackets](v2-walk-through-the-brackets/README.md) | Walk through the brackets | `O(n)` | `O(n)` | [▶ animation](v2-walk-through-the-brackets/animation/index.html) |
