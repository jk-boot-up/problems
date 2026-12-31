# 1463. Cherry Pickup II — v1: Recursion with memory

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/cherry-pickup-ii/)

## Problem

Two robots start in the upper left and upper right corner and go down one row per step, each to one of the three cells below. Each cell is collected once, also if both stand on it. Return the largest number of cherries.

**Example**
```
[[3,1,1],[2,5,1],[1,5,5],[2,1,1]] → 24
```

**Constraints**
* up to `70 × 70` cells with up to `100` cherries

## Approach: Recursion with memory

> Ask how much can still be collected from here down.

**Top down.** The state is row and both columns; its result is stored at the first computation. Only reachable states are visited, but all rows stay in memory.

* Time: **O(rows · cols²)** — each state once with nine moves.
* Space: **O(rows · cols²)** — the memory.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1463/v1/CherryPickupTwo.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1463/v1/CherryPickupTwoTest.java` | JUnit 6 tests |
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

* [v2-row-by-row-for-both-robots](../v2-row-by-row-for-both-robots/README.md): Row by row for both robots (`O(rows · cols²)` time, `O(cols²)` space)
