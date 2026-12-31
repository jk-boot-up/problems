# 1796. Second Largest Digit in a String — v1: Mark the digits

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/second-largest-digit-in-a-string/)

## Problem

Return the second largest different digit that occurs in `s`, or -1.

**Example**
```
"dfa12321afd" → 2
"abc1111"     → -1
```

**Constraints**
* `1 <= s.length <= 500`, lowercase letters and digits

## Approach: Mark the digits

> Mark which of the ten digits occur and read the marks from the top.

**Ten marks.** Independent of the order in the text. The second mark from the top is the answer.

* Time: **O(n)** — one pass, plus ten marks.
* Space: **O(1)** — ten marks.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1796/v1/SecondLargestDigit.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1796/v1/SecondLargestDigitTest.java` | JUnit 6 tests |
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

* [v2-keep-the-two-largest](../v2-keep-the-two-largest/README.md): Keep the two largest (`O(n)` time, `O(1)` space)
