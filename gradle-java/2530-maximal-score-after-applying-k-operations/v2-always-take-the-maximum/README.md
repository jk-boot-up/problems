# 2530. Maximal Score After Applying K Operations — v2: Always take the maximum

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximal-score-after-applying-k-operations/)

## Problem

One operation chooses a number `x`, adds it to the score and replaces it by `ceil(x / 3)`. Return the largest score after exactly `k` operations.

**Example**
```
[10,10,10,10,10], k = 5 → 50
[1,10,3,3,3], k = 3     → 17   (10 + 4 + 3)
```

**Constraints**
* up to `10^5` numbers and operations, values up to `10^9`

## Approach: Always take the maximum

> A max-heap returns the largest number and takes back a third of it.

**Greedy.** Taking the largest number now is never worse, since a smaller one stays available. `ceil(x / 3)` is `(x + 2) / 3` with whole numbers.

* Time: **O(n + k log n)** — one removal and one insertion per operation.
* Space: **O(n)** — the heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2530/v2/ScoreAfterOperations.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2530/v2/ScoreAfterOperationsTest.java` | JUnit 6 tests |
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

* [v1-search-the-maximum](../v1-search-the-maximum/README.md): Search the maximum (`O(n · k)` time, `O(1)` space)
