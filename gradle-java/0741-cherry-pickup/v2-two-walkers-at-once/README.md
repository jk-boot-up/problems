# 741. Cherry Pickup — v2: Two walkers at once

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/cherry-pickup/)

## Problem

An `n x n` grid holds `1` (cherry), `0` (empty) or `-1` (thorn). Walk from the top-left to the bottom-right moving right or down, then back moving left or up,
picking up cherries (each only once) and avoiding thorns. Return the most cherries, or `0` if there is no way through.

**Example**
```
[[0,1,-1],[1,0,-1],[1,1,1]]  → 5
[[1,1,-1],[1,-1,1],[-1,1,1]] → 0
```

**Constraints**
* `1 <= n <= 50`, both corners are free of thorns

## Approach: Two walkers at once

> Going there and back equals two walkers going there together; track both by diagonal.

**Two walkers.** The way back, reversed, is another way there. So send two walkers from the start at the same time. After `t` steps they stand on the same
diagonal, so rows `r1` and `r2` describe the state (`c = t - r`). They share a cell only if `r1 == r2`; then count its cherry once. Each state comes from four
earlier ones: each walker came from above or from the left.

* Time: **O(n³)** — 2n diagonals times n² pairs of rows.
* Space: **O(n²)** — one table per diagonal.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0741/v2/CherryPickup.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0741/v2/CherryPickupTest.java` | JUnit 6 tests |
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

* [v1-memoized-recursion-over-both-walkers](../v1-memoized-recursion-over-both-walkers/README.md): Memoized recursion over both walkers (`O(n³)` time, `O(n³)` space)
