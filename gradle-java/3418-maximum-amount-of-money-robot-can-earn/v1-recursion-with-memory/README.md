# 3418. Maximum Amount of Money Robot Can Earn — v1: Recursion with memory

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-amount-of-money-robot-can-earn/)

## Problem

A robot goes from the upper left to the lower right cell, only right or down. It collects positive values and loses negative ones to robbers. It may neutralize the robbers in at most 2 cells, which then cost nothing. Return the largest profit (it can be negative).

**Example**
```
[[0,1,-1],[1,-2,3],[2,-3,4]] → 8
[[10,10,10],[10,10,10]]      → 40
```

**Constraints**
* up to `500 × 500` cells

## Approach: Recursion with memory

> Ask for the best profit from a cell to the goal.

**Top down.** The state is the cell and the number of neutralizations left. Each state is computed once and stored.

* Time: **O(m · n)** — three states per cell.
* Space: **O(m · n)** — memory and recursion depth `m + n`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3418/v1/RobotMoney.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3418/v1/RobotMoneyTest.java` | JUnit 6 tests |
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

* [v2-three-values-per-cell](../v2-three-values-per-cell/README.md): Three values per cell (`O(m · n)` time, `O(n)` space)
