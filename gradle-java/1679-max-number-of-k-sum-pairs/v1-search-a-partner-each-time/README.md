# 1679. Max Number of K-Sum Pairs — v1: Search a partner each time

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-number-of-k-sum-pairs/)

## Problem

In one operation, remove two numbers whose sum is `k`. Return the maximum number of operations.

**Example**
```
nums = [1,2,3,4], k = 5   → 2
nums = [3,1,3,4,3], k = 6 → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Approach: Search a partner each time

> For every unused number, look for a second one that completes the sum.

**Brute force.** Used numbers are marked. It does not matter which partner is taken, since all partners have the same value.

* Time: **O(n²)** — one search per number.
* Space: **O(n)** — the marks.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1679/v1/MaxKSumPairs.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1679/v1/MaxKSumPairsTest.java` | JUnit 6 tests |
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

* [v2-sort-and-close-in](../v2-sort-and-close-in/README.md): Sort and close in (`O(n log n)` time, `O(1)` space)
* [v3-hash-map-of-waiting-numbers](../v3-hash-map-of-waiting-numbers/README.md): Hash map of waiting numbers (`O(n)` time, `O(n)` space)
