# 3021. Alice and Bob Playing Flower Game — v1: Test all pairs

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/alice-and-bob-playing-flower-game/)

## Problem

Between two players on a circle there are `x` flowers on one side and `y` on the other. Alice begins; in turns, each takes one flower from either side. Whoever takes the last flower wins. Count the pairs `(x, y)` with `1 <= x <= n`, `1 <= y <= m` for which Alice wins.

**Example**
```
n = 3, m = 2 → 3   ((1,2), (2,1), (3,2))
n = 1, m = 1 → 0
```

**Constraints**
* `1 <= n, m <= 10^5`

## Approach: Test all pairs

> Go through all pairs and count the odd sums.

**Brute force.** This confirms the formula for small numbers; for `10^5` each, ten billion pairs are too many.

* Time: **O(n · m)** — all pairs.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3021/v1/FlowerGame.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3021/v1/FlowerGameTest.java` | JUnit 6 tests |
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

* [v2-odd-total](../v2-odd-total/README.md): Odd total (`O(1)` time, `O(1)` space)
