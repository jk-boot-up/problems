# 2296. Design a Text Editor

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-a-text-editor/)

## Problem

Design a text editor with a cursor: `addText(text)` inserts at the cursor; `deleteText(k)` deletes up to `k` characters to its left and returns how many; `cursorLeft(k)` and `cursorRight(k)` move the cursor by up to `k` and return the last `min(10, len)` characters
to its left.

**Example**
```
addText("leetcode"), deleteText(4) → 4, addText("practice")
cursorRight(3) → "etpractice", cursorLeft(8) → "leet", deleteText(10) → 4
cursorLeft(2) → "", cursorRight(6) → "practi"
```

**Constraints**
* `1 <= text.length, k <= 40`, up to `2 * 10^4` calls

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-one-string-and-an-index](v1-one-string-and-an-index/README.md) | One string and an index | `O(n)` | `O(n)` | [▶ animation](v1-one-string-and-an-index/animation/index.html) |
| [v2-two-stacks-around-the-cursor](v2-two-stacks-around-the-cursor/README.md) | Two stacks around the cursor | `O(k)` | `O(n)` | [▶ animation](v2-two-stacks-around-the-cursor/animation/index.html) |
