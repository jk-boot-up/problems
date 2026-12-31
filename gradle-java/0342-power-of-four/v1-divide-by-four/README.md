# 342. Power of Four — v1: Divide by four

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/power-of-four/)

## Problem

Return `true` if `n` is a power of four.

**Example**
```
16 → true
5  → false
1  → true
```

**Constraints**
* `-2^31 <= n <= 2^31 - 1`

## Approach: Divide by four

> Divide as long as possible and look at the rest.

**Direct test.** A power of four consists only of factors 4, so 1 must be left at the end. Zero and negative numbers are excluded first.

* Time: **O(log n)** — at most 15 divisions.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0342/v1/PowerOfFour.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0342/v1/PowerOfFourTest.java` | JUnit 6 tests |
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

* [v2-single-bit-at-an-even-position](../v2-single-bit-at-an-even-position/README.md): Single bit at an even position (`O(1)` time, `O(1)` space)
