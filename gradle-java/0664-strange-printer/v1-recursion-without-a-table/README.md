# 664. Strange Printer — v1: Recursion without a table

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/strange-printer/)

## Problem

A printer can print a run of one character per turn, anywhere, over what is already there. Return the minimum number of turns to print `s`.

**Example**
```
"aaabbb" → 2
"aba"    → 2
```

**Constraints**
* `1 <= s.length <= 100`

## Approach: Recursion without a table

> The same choice, solved again for every interval that comes up.

**Plain recursion.** The cost of an interval is the best over printing the first letter alone or sharing with any equal letter. The same intervals are computed many times.

* Time: **O(3^n)** — two smaller intervals for every split point.
* Space: **O(n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0664/v1/StrangePrinter.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0664/v1/StrangePrinterTest.java` | JUnit 6 tests |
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

* [v2-interval-dp](../v2-interval-dp/README.md): Interval DP (`O(n³)` time, `O(n²)` space)
