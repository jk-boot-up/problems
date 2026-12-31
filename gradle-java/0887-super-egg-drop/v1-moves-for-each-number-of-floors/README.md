# 887. Super Egg Drop — v1: Moves for each number of floors

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/super-egg-drop/)

## Problem

With `k` eggs, find the highest floor (from 0 to `n`) from which an egg survives a fall. Broken eggs are lost, others can be reused. Return the fewest moves that are sufficient in every case.

**Example**
```
k = 1, n = 2  → 2
k = 2, n = 6  → 3
k = 3, n = 14 → 4
```

**Constraints**
* `1 <= k <= 100`, `1 <= n <= 10^4`

## Approach: Moves for each number of floors

> Choose the best floor for every building height and search it with bisection.

**The direct DP.** `moves[e][f] = 1 + min over x of max(moves[e-1][x-1], moves[e][f-x])`. With growing `x`, the first part rises and the second falls, so the best `x` is where they cross. Only the row for one egg less is needed.

* Time: **O(k · n · log n)** — a binary search for each state.
* Space: **O(n)** — two rows.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0887/v1/SuperEggDrop.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0887/v1/SuperEggDropTest.java` | JUnit 6 tests |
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

* [v2-floors-that-m-moves-can-cover](../v2-floors-that-m-moves-can-cover/README.md): Floors that m moves can cover (`O(k · m)` time, `O(k)` space)
