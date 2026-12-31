# 887. Super Egg Drop — v2: Floors that m moves can cover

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

## Approach: Floors that m moves can cover

> Ask the opposite question: how many floors can be checked with m moves and e eggs?

**Reverse the DP.** `floors[e]` is the number of floors that can be decided with the moves so far and `e` eggs. One more move on some floor: if the egg breaks, `floors[e - 1]` floors below can still be decided; if not, `floors[e]` above. Together with the floor itself: `floors[e] + floors[e - 1] + 1`. Stop as soon as `n` floors are covered.

* Time: **O(k · m)** — `m` is the answer: at most `n` with one egg, about `log n` with many.
* Space: **O(k)** — one number per egg.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0887/v2/SuperEggDrop.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0887/v2/SuperEggDropTest.java` | JUnit 6 tests |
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

* [v1-moves-for-each-number-of-floors](../v1-moves-for-each-number-of-floors/README.md): Moves for each number of floors (`O(k · n · log n)` time, `O(n)` space)
