# 788. Rotated Digits — v2: Reuse the result without the last digit

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rotated-digits/)

## Problem

Rotating by 180° keeps 0, 1, 8, swaps 2 with 5 and 6 with 9, and makes 3, 4, 7 invalid. A number is good if all its digits stay valid and the number changes. Return how many numbers from 1 to `n` are good.

**Example**
```
10 → 4   (2, 5, 6, 9)
1  → 0
2  → 1
```

**Constraints**
* `1 <= n <= 10^4`

## Approach: Reuse the result without the last digit

> A number is good if its front part or its last digit changes and neither is invalid.

**Three states.** 0 = unchanged, 1 = changed, 2 = invalid. The state of `i` is the larger of the state of `i / 10` and the state of the digit `i % 10`: invalid beats changed, and changed beats unchanged. Count the numbers with state 1.

* Time: **O(n)** — constant work per number.
* Space: **O(n)** — the states.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0788/v2/RotatedDigits.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0788/v2/RotatedDigitsTest.java` | JUnit 6 tests |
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

* [v1-check-every-number](../v1-check-every-number/README.md): Check every number (`O(n log n)` time, `O(1)` space)
