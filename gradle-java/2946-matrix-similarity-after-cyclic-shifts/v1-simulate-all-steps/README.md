# 2946. Matrix Similarity After Cyclic Shifts — v1: Simulate all steps

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/matrix-similarity-after-cyclic-shifts/)

## Problem

In each of `k` steps, every row with an even index is shifted cyclically to the left by one, every row with an odd index to the right. Return whether the matrix equals the original after all steps.

**Example**
```
[[1,2,3],[4,5,6],[7,8,9]], k = 4       → false
[[1,2,1,2],[5,5,5,5],[6,3,6,3]], k = 2 → true
```

**Constraints**
* up to `25 × 25` numbers, `1 <= k <= 50`

## Approach: Simulate all steps

> Really shift the rows k times and compare at the end.

**Simulation.** Work on a copy of each row; `System.arraycopy` moves everything by one place.

* Time: **O(k · m · n)** — all cells in each step.
* Space: **O(n)** — one copied row.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2946/v1/CyclicShifts.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2946/v1/CyclicShiftsTest.java` | JUnit 6 tests |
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

* [v2-compare-with-the-shifted-index](../v2-compare-with-the-shifted-index/README.md): Compare with the shifted index (`O(m · n)` time, `O(1)` space)
