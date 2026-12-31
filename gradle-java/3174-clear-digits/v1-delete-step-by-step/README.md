# 3174. Clear Digits — v1: Delete step by step

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/clear-digits/)

## Problem

Repeatedly delete the first digit together with the closest non-digit on its left, until no digit is left. Return the result.

**Example**
```
"abc"  → "abc"
"cb34" → ""
```

**Constraints**
* `1 <= s.length <= 100`; every digit has a partner

## Approach: Delete step by step

> Search the first digit again and again and delete it with the character before it.

**Literal simulation.** Before the first digit there are only letters, so its partner is directly on its left. Each deletion shifts the rest.

* Time: **O(n²)** — a search and a shift per digit.
* Space: **O(n)** — the changing text.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3174/v1/ClearDigits.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3174/v1/ClearDigitsTest.java` | JUnit 6 tests |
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

* [v2-digits-pop-letters](../v2-digits-pop-letters/README.md): Digits pop letters (`O(n)` time, `O(n)` space)
