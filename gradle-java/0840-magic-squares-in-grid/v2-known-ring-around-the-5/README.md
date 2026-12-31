# 840. Magic Squares In Grid — v2: Known ring around the 5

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

## Approach: Known ring around the 5

> All 3 × 3 magic squares are rotations or reflections of one, so the ring around the center is always the same cycle.

**Use the structure.** The center must be 5 and the corners are even. Read clockwise around the center, the numbers form the cycle `8 1 6 7 2 9 4 3`, or the same backwards. So take the ring as a text and search it in the doubled cycle, in both directions. An odd start would mean odd corners, so the ring begins with a corner that must be even.

* Time: **O(m · n)** — a constant number of steps for each part.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0840/v2/MagicSquares.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0840/v2/MagicSquaresTest.java` | JUnit 6 tests |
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

* [v1-check-the-definition](../v1-check-the-definition/README.md): Check the definition (`O(m · n)` time, `O(1)` space)
