# 375. Guess Number Higher or Lower II — v1: Plain recursion

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/guess-number-higher-or-lower-ii/)

## Problem

A number from `1` to `n` is to be guessed. Each wrong guess `x` costs `x`, and you learn whether the number is higher or lower. Return the amount of money that is enough in every case.

**Example**
```
n = 10 → 16
n = 1  → 0
n = 2  → 1
```

**Constraints**
* `1 <= n <= 200`

## Approach: Plain recursion

> Try each guess and solve both sides again every time.

**Definition as code.** Shows the rule directly; the same intervals are solved over and over.

* Time: **O(3^n)** — without a memory, the number of calls triples with each additional number.
* Space: **O(n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0375/v1/GuessNumberTwo.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0375/v1/GuessNumberTwoTest.java` | JUnit 6 tests |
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

* [v2-cheapest-worst-case-per-interval](../v2-cheapest-worst-case-per-interval/README.md): Cheapest worst case per interval (`O(n³)` time, `O(n²)` space)
