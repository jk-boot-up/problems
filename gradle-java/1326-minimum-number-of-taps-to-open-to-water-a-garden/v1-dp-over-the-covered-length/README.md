# 1326. Minimum Number of Taps to Open to Water a Garden — v1: DP over the covered length

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-taps-to-open-to-water-a-garden/)

## Problem

A garden runs from 0 to `n` with a tap at every integer point. Tap `i` waters `[i - ranges[i], i + ranges[i]]`. Return the minimum number of taps to open so the whole garden is watered, or
-1.

**Example**
```
n = 5, ranges = [3,4,1,1,0,0] → 1
n = 3, ranges = [0,0,0,0]     → -1
```

**Constraints**
* `1 <= n <= 10^4`, `0 <= ranges[i] <= 100`

## Approach: DP over the covered length

> dp[x] is the fewest taps that water 0 to x; each tap improves every point in its range.

**Relax ranges.** Handle taps from left to right. A tap covering `[l, r]` can water up to any `x` in it at the cost `dp[l] + 1`, since everything up to `l` is watered already.

* Time: **O(n · R)** — `R` is the largest range.
* Space: **O(n)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1326/v1/MinTapsToWaterGarden.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1326/v1/MinTapsToWaterGardenTest.java` | JUnit 6 tests |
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

* [v2-greedy-reach](../v2-greedy-reach/README.md): Greedy reach (`O(n)` time, `O(n)` space)
