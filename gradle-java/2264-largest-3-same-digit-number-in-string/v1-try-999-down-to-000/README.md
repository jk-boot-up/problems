# 2264. Largest 3-Same-Digit Number in String — v1: Try 999 down to 000

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-3-same-digit-number-in-string/)

## Problem

A good integer is a substring of three equal digits. Return the largest one as a string, or `""`.

**Example**
```
"6777133339" → "777"
"2300019"    → "000"
"42352338"   → ""
```

**Constraints**
* `3 <= num.length <= 1000`

## Approach: Try 999 down to 000

> Search the ten possible answers in falling order.

**Few candidates.** Only ten strings are possible. The first one contained in `num` is the answer.

* Time: **O(n)** — at most ten searches.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2264/v1/LargestGoodInteger.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2264/v1/LargestGoodIntegerTest.java` | JUnit 6 tests |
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

* [v2-compare-with-the-two-before](../v2-compare-with-the-two-before/README.md): Compare with the two before (`O(n)` time, `O(1)` space)
