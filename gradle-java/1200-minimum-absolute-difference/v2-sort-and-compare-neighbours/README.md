# 1200. Minimum Absolute Difference — v2: Sort and compare neighbours

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-absolute-difference/)

## Problem

Given distinct integers `arr`, return every pair `[a, b]` with `a < b` whose difference is the minimum over all pairs, in ascending order.

**Example**
```
[4,2,1,3]                   → [[1,2],[2,3],[3,4]]
[1,3,6,10,15]               → [[1,3]]
[3,8,-10,23,19,-4,-14,27]   → [[-14,-10],[19,23],[23,27]]
```

**Constraints**
* `2 <= arr.length <= 10^5`, `-10^6 <= arr[i] <= 10^6`

## Approach: Sort and compare neighbours

> After sorting, the closest pairs are always neighbours.

**Only neighbours matter.** In sorted order, two numbers that are not adjacent have another number between them, so their gap is larger than some
neighbour gap. Scan neighbours; when a smaller gap appears, throw the collected pairs away and start again.

* Time: **O(n log n)** — sorting dominates.
* Space: **O(n)** — the sorted copy and the answer.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1200/v2/MinimumAbsDifference.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1200/v2/MinimumAbsDifferenceTest.java` | JUnit 6 tests |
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

* [v1-compare-every-pair](../v1-compare-every-pair/README.md): Compare every pair (`O(n²)` time, `O(n)` space)
