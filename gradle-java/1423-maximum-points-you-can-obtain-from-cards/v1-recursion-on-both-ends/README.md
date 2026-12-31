# 1423. Maximum Points You Can Obtain from Cards — v1: Recursion on both ends

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-points-you-can-obtain-from-cards/)

## Problem

Cards lie in a row. In each of exactly `k` steps you take one card from either end. Return the maximum total of `cardPoints` you can collect.

**Example**
```
[1,2,3,4,5,6,1],  k = 3 → 12
[2,2,2],          k = 2 → 4
[9,7,7,9,7,7,9],  k = 7 → 55
```

**Constraints**
* `1 <= k <= cardPoints.length <= 10^5`

## Approach: Recursion on both ends

> Try the left card and the right card at every step.

**Try everything.** `take(l, r, k)` is the better of taking card `l` or card `r` and solving the rest.

* Time: **O(2^k)** — two choices per step.
* Space: **O(k)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1423/v1/MaxPointsFromCards.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1423/v1/MaxPointsFromCardsTest.java` | JUnit 6 tests |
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

* [v2-window-over-the-cards-you-leave](../v2-window-over-the-cards-you-leave/README.md): Window over the cards you leave (`O(k)` time, `O(1)` space)
