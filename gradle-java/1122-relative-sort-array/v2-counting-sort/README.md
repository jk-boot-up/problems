# 1122. Relative Sort Array — v2: Counting sort

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/relative-sort-array/)

## Problem

Sort `arr1` so that its elements follow the order of `arr2` (different values, all contained in `arr1`); the others come at the end in ascending order.

**Example**
```
[2,3,1,3,2,4,6,7,9,2,19], [2,1,4,3,9,6] → [2,2,2,1,4,3,3,9,6,7,19]
[28,6,22,8,44,17], [22,28,8,6]          → [22,28,8,6,17,44]
```

**Constraints**
* up to `1000` elements, values from 0 to 1000

## Approach: Counting sort

> Count the values, write them in the order of arr2, and then the rest in increasing order.

**Buckets for 0 to 1000.** After counting, take the values of `arr2` in order and write all copies. What is left in the counters is written from small to large.

* Time: **O(n + V)** — `V = 1000`, the largest value.
* Space: **O(V)** — the counters, a fixed size.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1122/v2/RelativeSortArray.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1122/v2/RelativeSortArrayTest.java` | JUnit 6 tests |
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

* [v1-sort-with-a-rank-map](../v1-sort-with-a-rank-map/README.md): Sort with a rank map (`O(n log n)` time, `O(n)` space)
