# 2302. Count Subarrays With Score Less Than K — v1: Prefix sums and binary search

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-subarrays-with-score-less-than-k/)

## Problem

The score of a subarray is its sum times its length. Return the number of subarrays with a score strictly less than `k`.

**Example**
```
[2,1,4,3,5], k = 10 → 6
[1,1,1], k = 5      → 5
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= k <= 10^15`

## Approach: Prefix sums and binary search

> For each end, search the first start whose score is low enough.

**Monotone scores.** With a fixed end, the score falls when the start moves to the right. Prefix sums give each score in constant time, so bisection finds the first valid start.

* Time: **O(n log n)** — one search per end.
* Space: **O(n)** — the prefix sums.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2302/v1/ScoreBelowK.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2302/v1/ScoreBelowKTest.java` | JUnit 6 tests |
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

* [v2-shrink-while-the-score-is-too-high](../v2-shrink-while-the-score-is-too-high/README.md): Shrink while the score is too high (`O(n)` time, `O(1)` space)
