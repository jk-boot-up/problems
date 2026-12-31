# 273. Integer to English Words — v1: Recursion by the largest unit

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/integer-to-english-words/)

## Problem

Convert a non-negative integer to its English words representation.

**Example**
```
123        → "One Hundred Twenty Three"
12345      → "Twelve Thousand Three Hundred Forty Five"
1234567    → "One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven"
```

**Constraints**
* `0 <= num <= 2^31 - 1`

## Approach: Recursion by the largest unit

> Split at the largest unit that fits and call the method for both parts.

**One rule for all sizes.** For a unit such as Million, Thousand or Hundred, the text is: words of the quotient, the unit, words of the remainder. Below 100, tens and small numbers come from two tables. Empty parts add nothing.

* Time: **O(1)** — at most ten digits.
* Space: **O(1)** — short texts and a small recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0273/v1/IntegerToEnglish.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0273/v1/IntegerToEnglishTest.java` | JUnit 6 tests |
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

* [v2-three-digit-groups](../v2-three-digit-groups/README.md): Three-digit groups (`O(1)` time, `O(1)` space)
