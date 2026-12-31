# 2296. Design a Text Editor — v2: Two stacks around the cursor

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

## Approach: Two stacks around the cursor

> Text left of the cursor in one stack, text right of it in another; moving the cursor moves characters between them.

**Cursor between two stacks.** All work happens at the cursor, which is the top of both stacks. Adding pushes to the left stack, deleting pops from it, and moving pops from one and pushes to the other. The text itself is never shifted.

* Time: **O(k)** — per call, independent of the length of the text.
* Space: **O(n)** — the text.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2296/v2/TextEditor.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2296/v2/TextEditorTest.java` | JUnit 6 tests |
| `animation/index.html` | Animated walkthrough with spoken narration |
| `HOW_TO_RUN.md`, `.html`, `.pdf` | How to run this project, step by step |

## Build and test

Step-by-step guide: [Markdown](HOW_TO_RUN.md), [HTML](HOW_TO_RUN.html) or [PDF](HOW_TO_RUN.pdf).

This folder is a standalone Gradle 9.8.2 project. Only a JDK is needed to start Gradle; JDK 25 is downloaded
automatically if it is missing.

```bash
./gradlew test
```

## Animation

Open [`animation/index.html`](animation/index.html) in a browser. It has three tabs:

* **Problem:** the statement and the key idea.
* **Walkthrough:** pick a scenario and press **Play**. Each step is animated and read aloud by your browser's speech
  engine (use the 🔊 *Narration* button to turn the voice on or off; Amy reads unless you choose another voice from the list). Keys: space = play/pause, ← / → = step, 1–9 = scenario.
* **Complexity:** time and space cost, plotted against the common growth curves, and compared with the other approaches.

Switch between Light, Medium and Dark themes in the header.

## Other approaches

* [v1-one-string-and-an-index](../v1-one-string-and-an-index/README.md): One string and an index (`O(n)` time, `O(n)` space)
