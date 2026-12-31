# 400. Nth Digit — v1: Go through the numbers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/nth-digit/)

## Problem

Return the `n`-th digit of the sequence `1, 2, 3, …, 9, 10, 11, …` written without gaps.

**Example**
```
3  → 3
11 → 0   (the 0 of 10)
```

**Constraints**
* `1 <= n <= 2^31 - 1`

## Approach: Go through the numbers

> Subtract the length of each number until the digit is reached.

**Simulation.** Keep the current number of digits and raise it when a power of ten is passed.

* Time: **O(n)** — up to about `n / 9` numbers for large `n`.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0400/v1/NthDigit.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0400/v1/NthDigitTest.java` | JUnit 6 tests |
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

* [v2-skip-blocks-of-equal-length](../v2-skip-blocks-of-equal-length/README.md): Skip blocks of equal length (`O(log n)` time, `O(1)` space)
