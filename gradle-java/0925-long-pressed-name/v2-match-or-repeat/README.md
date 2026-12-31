# 925. Long Pressed Name — v2: Match or repeat

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/long-pressed-name/)

## Problem

While typing `name`, some keys may have been pressed too long, so that a character appears several times. Return whether `typed` can be the result.

**Example**
```
name = "alex", typed = "aaleex"   → true
name = "saeed", typed = "ssaaedd" → false
```

**Constraints**
* `1 <= name.length, typed.length <= 1000`

## Approach: Match or repeat

> Each typed character is either the next one of the name or a repetition of the one before it.

**Two pointers.** If the characters are equal, both move on. Otherwise the typed character must equal the previous typed one; it is skipped. In the end, the whole name must have been matched.

* Time: **O(n + m)** — one pass over both.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0925/v2/LongPressedName.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0925/v2/LongPressedNameTest.java` | JUnit 6 tests |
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

* [v1-compare-groups](../v1-compare-groups/README.md): Compare groups (`O(n + m)` time, `O(n + m)` space)
