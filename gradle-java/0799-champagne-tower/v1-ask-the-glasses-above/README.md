# 799. Champagne Tower — v1: Ask the glasses above

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/champagne-tower/)

## Problem

Glasses form a pyramid with `i + 1` glasses in row `i`. `poured` cups are poured into the top glass; what a full glass cannot hold flows in equal parts to the two glasses below. Return how full glass `query_glass` in row `query_row` is.

**Example**
```
poured = 1, row 1, glass 1 → 0.0
poured = 2, row 1, glass 1 → 0.5
poured = 100000009, row 33, glass 17 → 1.0
```

**Constraints**
* `0 <= poured <= 10^9`, `query_row < 100`

## Approach: Ask the glasses above

> A glass receives half of the overflow of its two upper neighbours.

**Top down with memory.** The amount of a glass is defined by the two above it. Without storing the results, the number of calls would double with each row.

* Time: **O(r²)** — each glass once.
* Space: **O(r²)** — the stored amounts.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0799/v1/ChampagneTower.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0799/v1/ChampagneTowerTest.java` | JUnit 6 tests |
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

* [v2-pour-row-by-row](../v2-pour-row-by-row/README.md): Pour row by row (`O(r²)` time, `O(r)` space)
