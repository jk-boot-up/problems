# 470. Implement Rand10() Using Rand7() — v2: Two calls as one of 49

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Randomized &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/implement-rand10-using-rand7/)

## Problem

`rand7()` returns each number from 1 to 7 with equal probability. Build `rand10()` from it, which returns each number from 1 to 10 with equal probability. No other source of randomness is allowed.

**Example**
```
three calls → for example 3, 8, 10
```

**Constraints**
* up to `10^5` calls

## Approach: Two calls as one of 49

> Two calls give 49 equally likely numbers; use 40 of them and throw the rest away.

**Rejection sampling.** `7 · (rand7() - 1) + rand7()` is uniform from 1 to 49. The first 40 values are four complete groups of ten; taken modulo 10, they are uniform. For 41 to 49, try again. Adding two calls directly would not work, because sums in the middle are more likely.

* Time: **O(1)** — expected: 49/40 rounds of 2 calls, so 2.45 calls of `rand7`.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0470/v2/Rand10FromRand7.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0470/v2/Rand10FromRand7Test.java` | JUnit 6 tests |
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

* [v1-half-and-fifth-separately](../v1-half-and-fifth-separately/README.md): Half and fifth separately (`O(1)` time, `O(1)` space)
