# 2296. Design a Text Editor — v1: One string and an index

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

## Approach: One string and an index

> Keep the text in one builder and the cursor as a number.

**Edit in place.** Inserting and deleting at the cursor shift everything to its right. Moving the cursor is only a change of the number.

* Time: **O(n)** — per insert or delete; cursor moves are O(1).
* Space: **O(n)** — the text.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2296/v1/TextEditor.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2296/v1/TextEditorTest.java` | JUnit 6 tests |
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

* [v2-two-stacks-around-the-cursor](../v2-two-stacks-around-the-cursor/README.md): Two stacks around the cursor (`O(k)` time, `O(n)` space)
