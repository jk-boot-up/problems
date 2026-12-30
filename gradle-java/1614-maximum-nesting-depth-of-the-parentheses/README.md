# 1614. Maximum Nesting Depth of the Parentheses

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-nesting-depth-of-the-parentheses/)

## Problem

Return the largest number of nested parentheses in the valid expression `s`, which may also contain digits and `+ - * /`.

**Example**
```
"(1+(2*3)+((8)/4))+1" → 3
"()(())((()()))"      → 3
```

**Constraints**
* `1 <= s.length <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-remove-inner-pairs-in-rounds](v1-remove-inner-pairs-in-rounds/README.md) | Remove inner pairs in rounds | `O(n²)` | `O(n)` | [▶ animation](v1-remove-inner-pairs-in-rounds/animation/index.html) |
| [v2-count-open-brackets](v2-count-open-brackets/README.md) | Count open brackets | `O(n)` | `O(1)` | [▶ animation](v2-count-open-brackets/animation/index.html) |
