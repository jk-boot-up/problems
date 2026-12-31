# 2529. Maximum Count of Positive Integer and Negative Integer — v2: Two borders by binary search

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-count-of-positive-integer-and-negative-integer/)

## Problem

`nums` is sorted in ascending order. Return the larger of the number of positive and the number of negative integers (0 is neither).

**Example**
```
[-2,-1,-1,1,2,3]   → 3
[-3,-2,-1,0,0,1,2] → 3
[5,20,66,1314]     → 4
```

**Constraints**
* `1 <= nums.length <= 2000`

## Approach: Two borders by binary search

> The first number that is not negative and the first positive one give both counts.

**Lower bound.** The index of the first element `>= 0` is the number of negative ones. The number of positive ones is `n` minus the index of the first element `>= 1`.

* Time: **O(log n)** — two binary searches.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2529/v2/PositiveNegativeCount.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2529/v2/PositiveNegativeCountTest.java` | JUnit 6 tests |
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

* [v1-count-in-one-pass](../v1-count-in-one-pass/README.md): Count in one pass (`O(n)` time, `O(1)` space)
