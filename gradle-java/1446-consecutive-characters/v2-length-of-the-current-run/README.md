# 1446. Consecutive Characters — v2: Length of the current run

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/consecutive-characters/)

## Problem

Return the length of the longest substring that consists of only one letter.

**Example**
```
"leetcode"           → 2
"abbcccddddeeeeedcba" → 5
```

**Constraints**
* `1 <= s.length <= 500`

## Approach: Length of the current run

> Count equal neighbours and start again at each change.

**One counter.** If the letter equals the one before, the run grows by one; otherwise, a new run of length 1 begins. Keep the maximum.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1446/v2/PowerOfString.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1446/v2/PowerOfStringTest.java` | JUnit 6 tests |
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

* [v1-extend-from-each-index](../v1-extend-from-each-index/README.md): Extend from each index (`O(n²)` time, `O(1)` space)
