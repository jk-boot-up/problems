# 2441. Largest Positive Integer That Exists With Its Negative — v1: Compare all pairs

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-positive-integer-that-exists-with-its-negative/)

## Problem

Return the largest positive `k` for which both `k` and `-k` are in `nums`, or `-1`. There is no 0 in the array.

**Example**
```
[-1,2,-3,3]      → 3
[-1,10,6,7,-7,1] → 7
[-10,8,6,7,-2,-3] → -1
```

**Constraints**
* up to `1000` numbers from `-1000` to `1000`

## Approach: Compare all pairs

> Test each pair for a sum of 0.

**Brute force.** Two numbers are opposite if their sum is 0; a 0 does not occur.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2441/v1/LargestWithNegative.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2441/v1/LargestWithNegativeTest.java` | JUnit 6 tests |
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

* [v2-sort-and-close-in](../v2-sort-and-close-in/README.md): Sort and close in (`O(n log n)` time, `O(n)` space)
* [v3-set-of-seen-numbers](../v3-set-of-seen-numbers/README.md): Set of seen numbers (`O(n)` time, `O(n)` space)
