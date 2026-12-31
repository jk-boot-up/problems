# 1432. Max Difference You Can Get From Changing an Integer — v1: Try all replacements

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-difference-you-can-get-from-changing-an-integer/)

## Problem

Choose a digit `x` and a digit `y` and replace every `x` in `num` by `y`. Do this twice independently, giving `a` and `b`; no leading zero is allowed. Return the largest `a - b`.

**Example**
```
555 → 888   (999 − 111)
9   → 8
```

**Constraints**
* `1 <= num <= 10^8`

## Approach: Try all replacements

> There are only 100 pairs of digits.

**Brute force.** Replace `x` by `y` for all pairs, skip results with a leading zero, and keep the largest and smallest one.

* Time: **O(log num)** — 100 replacements of all digits.
* Space: **O(log num)** — the digits as text.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1432/v1/MaxDifferenceDigits.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1432/v1/MaxDifferenceDigitsTest.java` | JUnit 6 tests |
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

* [v2-choose-the-best-digit-directly](../v2-choose-the-best-digit-directly/README.md): Choose the best digit directly (`O(log num)` time, `O(log num)` space)
