# 3174. Clear Digits — v2: Digits pop letters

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

## Approach: Digits pop letters

> The closest letter on the left is the last one that is still there.

**Stack of letters.** Push letters; a digit removes the top. A `StringBuilder` is the stack and the result at the same time.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the letters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3174/v2/ClearDigits.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3174/v2/ClearDigitsTest.java` | JUnit 6 tests |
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

* [v1-delete-step-by-step](../v1-delete-step-by-step/README.md): Delete step by step (`O(n²)` time, `O(n)` space)
