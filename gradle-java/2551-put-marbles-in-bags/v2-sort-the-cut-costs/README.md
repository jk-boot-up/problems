# 2551. Put Marbles in Bags — v2: Sort the cut costs

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/put-marbles-in-bags/)

## Problem

Split `weights` into `k` non-empty contiguous bags. A bag from `i` to `j` costs `weights[i] + weights[j]`; the score is the sum of all costs. Return the difference between the largest and the smallest possible score.

**Example**
```
[1,3,5,1], k = 2 → 4
[1,3], k = 2     → 0
```

**Constraints**
* `1 <= k <= weights.length <= 10^5`

## Approach: Sort the cut costs

> Each cut between two bags costs the sum of its two neighbours, whatever the other cuts are.

**Independent cuts.** The first and last marble count in every split. A cut between `i` and `i + 1` adds `weights[i] + weights[i + 1]`. Choose `k - 1` cuts: the largest ones for the maximum, the smallest for the minimum.

* Time: **O(n log n)** — sorting the cut costs.
* Space: **O(n)** — the cut costs.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2551/v2/PutMarblesInBags.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2551/v2/PutMarblesInBagsTest.java` | JUnit 6 tests |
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

* [v1-dp-over-bags](../v1-dp-over-bags/README.md): DP over bags (`O(k · n²)` time, `O(n)` space)
