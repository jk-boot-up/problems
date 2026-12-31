# 2520. Count the Digits That Divide a Number — v1: Count each digit once

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-the-digits-that-divide-a-number/)

## Problem

Return how many digits of `num` divide `num`; repeated digits count each time. `num` contains no 0.

**Example**
```
7    → 1
121  → 2
1248 → 4
```

**Constraints**
* `1 <= num <= 10^9`

## Approach: Count each digit once

> Test the digits 1 to 9 once and add how often each occurs.

**Ten counters.** Count the digits first. At most nine divisions are needed, however long the number is.

* Time: **O(log num)** — one step per digit, plus nine tests.
* Space: **O(1)** — ten counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2520/v1/DigitsThatDivide.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2520/v1/DigitsThatDivideTest.java` | JUnit 6 tests |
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

* [v2-split-off-the-digits](../v2-split-off-the-digits/README.md): Split off the digits (`O(log num)` time, `O(1)` space)
