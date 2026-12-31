# 799. Champagne Tower — v2: Pour row by row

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

## Approach: Pour row by row

> Let everything flow into a glass first and pass on half of what is above one cup to each side.

**Simulate amounts, not time.** Compute how much arrives at each glass in total. The next row gets `(amount - 1) / 2` from every overflowing glass on both sides. Going from right to left allows a single array.

* Time: **O(r²)** — all glasses down to row `r`.
* Space: **O(r)** — one row.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0799/v2/ChampagneTower.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0799/v2/ChampagneTowerTest.java` | JUnit 6 tests |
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

* [v1-ask-the-glasses-above](../v1-ask-the-glasses-above/README.md): Ask the glasses above (`O(r²)` time, `O(r²)` space)
