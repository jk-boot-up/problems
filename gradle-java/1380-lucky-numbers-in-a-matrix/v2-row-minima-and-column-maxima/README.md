# 1380. Lucky Numbers in a Matrix — v2: Row minima and column maxima

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/lucky-numbers-in-a-matrix/)

## Problem

All numbers of the matrix are different. A lucky number is the smallest in its row and the largest in its column. Return all lucky numbers.

**Example**
```
[[3,7,8],[9,11,13],[15,16,17]]     → [15]
[[1,10,4,2],[9,3,8,7],[15,16,17,12]] → [12]
```

**Constraints**
* up to `50 × 50` numbers

## Approach: Row minima and column maxima

> Compute both extremes first; a lucky number is equal to both.

**Two arrays.** One pass gives the minimum of each row and the maximum of each column. Then compare each row minimum with each column maximum: since all numbers are different, equal values mean the same cell.

* Time: **O(m · n)** — two passes.
* Space: **O(m + n)** — the two arrays.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1380/v2/LuckyNumbers.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1380/v2/LuckyNumbersTest.java` | JUnit 6 tests |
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

* [v1-test-each-cell](../v1-test-each-cell/README.md): Test each cell (`O(m · n · (m + n))` time, `O(1)` space)
