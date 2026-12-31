# 837. New 21 Game — v2: Sum of the last probabilities

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/new-21-game/)

## Problem

Alice starts with 0 points and draws numbers from `1` to `maxPts`, all equally likely, while she has fewer than `k` points. Return the probability that she ends with at most `n` points.

**Example**
```
n = 10, k = 1, maxPts = 10  → 1.0
n = 6, k = 1, maxPts = 10   → 0.6
n = 21, k = 17, maxPts = 10 → 0.73278
```

**Constraints**
* `0 <= k <= n <= 10^4`, `1 <= maxPts <= 10^4`

## Approach: Sum of the last probabilities

> The probability of reaching i points is the average of a window of earlier probabilities.

**Forward DP with a window.** `reach[i]` is the probability of having exactly `i` points at some time. It is the sum of `reach[j]` for all `j < k` from which one draw leads to `i`, divided by `maxPts`. From `i` to `i + 1`, this window gains one value and loses one. The end states are `k … n`.

* Time: **O(n)** — constant work per number of points.
* Space: **O(n)** — the probabilities.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0837/v2/TwentyOneGame.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0837/v2/TwentyOneGameTest.java` | JUnit 6 tests |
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

* [v1-average-over-all-draws](../v1-average-over-all-draws/README.md): Average over all draws (`O(k · maxPts)` time, `O(k + maxPts)` space)
