# 1281. Subtract the Product and Sum of Digits of an Integer — v2: Take off digits

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/subtract-the-product-and-sum-of-digits-of-an-integer/)

## Problem

Return the product of the digits of `n` minus their sum.

**Example**
```
234  → 15   (24 − 9)
4421 → 21
```

**Constraints**
* `1 <= n <= 10^5`

## Approach: Take off digits

> Read the digits with modulo 10 and update product and sum together.

**One loop.** `n % 10` is the last digit and `n / 10` removes it.

* Time: **O(log n)** — one step per digit.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1281/v2/ProductMinusSum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1281/v2/ProductMinusSumTest.java` | JUnit 6 tests |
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

* [v1-work-on-the-text](../v1-work-on-the-text/README.md): Work on the text (`O(log n)` time, `O(log n)` space)
