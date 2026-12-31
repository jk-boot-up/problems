# 632. Smallest Range Covering Elements from K Lists — v1: Merge and slide a window

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/smallest-range-covering-elements-from-k-lists/)

## Problem

Given `k` sorted lists, return the smallest range `[a, b]` containing at least one number of each. A range is smaller if it is shorter, or equally long with a smaller start.

**Example**
```
[[4,10,15,24,26],[0,9,12,20],[5,18,22,30]] → [20,24]
[[1,2,3],[1,2,3],[1,2,3]]                  → [1,1]
```

**Constraints**
* `1 <= k <= 3500`, lists of up to 50 numbers

## Approach: Merge and slide a window

> Sort all numbers with their list number and find the shortest window that has every list.

**Minimum window.** After sorting, the answer is the shortest stretch that contains all `k` list numbers. Extend it to the right; while it is complete, record it and shrink from the left.

* Time: **O(N log N)** — sorting everything.
* Space: **O(N)** — the merged list.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0632/v1/SmallestRangeKLists.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0632/v1/SmallestRangeKListsTest.java` | JUnit 6 tests |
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

* [v2-heap-with-one-element-per-list](../v2-heap-with-one-element-per-list/README.md): Heap with one element per list (`O(N log k)` time, `O(k)` space)
