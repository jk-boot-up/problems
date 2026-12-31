# 1051. Height Checker — v2: Counting sort

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/height-checker/)

## Problem

Return the number of positions where `heights` differs from its sorted order.

**Example**
```
[1,1,4,2,1,3] → 3
[5,1,2,3,4]   → 5
[1,2,3,4,5]   → 0
```

**Constraints**
* `1 <= heights.length, heights[i] <= 100`

## Approach: Counting sort

> Heights go only up to 100, so counters produce the expected order while comparing.

**Walk through the counters.** Count each height. `h` is the smallest height that still has a count; it is the expected value for the next position. Compare and use up one count.

* Time: **O(n + 100)** — one pass plus the counters.
* Space: **O(1)** — 101 counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1051/v2/HeightChecker.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1051/v2/HeightCheckerTest.java` | JUnit 6 tests |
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

* [v1-sort-a-copy](../v1-sort-a-copy/README.md): Sort a copy (`O(n log n)` time, `O(n)` space)
