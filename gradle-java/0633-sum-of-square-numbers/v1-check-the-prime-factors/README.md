# 633. Sum of Square Numbers — v1: Check the prime factors

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-square-numbers/)

## Problem

Return whether there are integers `a` and `b` with `a² + b² = c`.

**Example**
```
5 → true   (1 + 4)
3 → false
```

**Constraints**
* `0 <= c <= 2^31 - 1`

## Approach: Check the prime factors

> By Fermat's theorem, primes of the form 4k + 3 must occur an even number of times.

**Number theory.** A number is a sum of two squares exactly if in its factorization every prime `p ≡ 3 (mod 4)` has an even exponent. Divide out the factors up to the square root; the rest is 1 or a prime.

* Time: **O(√c)** — trial division, often much shorter because `c` shrinks.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0633/v1/SumOfSquareNumbers.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0633/v1/SumOfSquareNumbersTest.java` | JUnit 6 tests |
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

* [v2-close-in-from-both-sides](../v2-close-in-from-both-sides/README.md): Close in from both sides (`O(√c)` time, `O(1)` space)
