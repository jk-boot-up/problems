# 43. Multiply Strings — v1: Add shifted partial products

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/multiply-strings/)

## Problem

Multiply two non-negative integers given as strings and return the product as a string, without converting the inputs to integers.

**Example**
```
"2" × "3" = "6",   "123" × "456" = "56088"
```

**Constraints**
* `1 <= num1.length, num2.length <= 200`; no leading zeros except "0".

## Approach: Add shifted partial products

> Multiply by one digit at a time and add the results as texts.

**As on paper, line by line.** For each digit of `num2`, multiply the result so far by 10 (append a zero) and add `num1` as often as the digit says. Only an addition of texts is needed. Each addition creates a new text.

* Time: **O(n · (m + n))** — at most nine additions per digit of `num2`.
* Space: **O(m + n)** — the current sum.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0043/v1/MultiplyStrings.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0043/v1/MultiplyStringsTest.java` | JUnit 6 tests |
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

* [v2-grade-school-multiplication](../v2-grade-school-multiplication/README.md): Grade-school multiplication (`O(m·n)` time, `O(m + n)` space)
