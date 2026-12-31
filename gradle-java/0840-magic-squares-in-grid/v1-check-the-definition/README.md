# 840. Magic Squares In Grid — v1: Check the definition

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/magic-squares-in-grid/)

## Problem

A 3 × 3 magic square contains the numbers 1 to 9 once each, and all rows, columns and both diagonals have the same sum. Return how many 3 × 3 parts of the grid are magic squares. The grid can also contain other numbers from 0 to 15.

**Example**
```
[[4,3,8,4],[9,5,1,9],[2,7,6,2]] → 1
[[8]]                           → 0
```

**Constraints**
* up to `10 × 10` numbers

## Approach: Check the definition

> Test the numbers and all eight sums for each part.

**Direct test.** A bitmask makes sure that 1 to 9 occur once each. Then all rows, columns and diagonals must have the sum 15, because the total is 45.

* Time: **O(m · n)** — a constant number of steps for each part.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0840/v1/MagicSquares.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0840/v1/MagicSquaresTest.java` | JUnit 6 tests |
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

* [v2-known-ring-around-the-5](../v2-known-ring-around-the-5/README.md): Known ring around the 5 (`O(m · n)` time, `O(1)` space)
