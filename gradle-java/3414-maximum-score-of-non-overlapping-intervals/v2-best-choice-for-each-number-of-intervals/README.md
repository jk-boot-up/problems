# 3414. Maximum Score of Non-overlapping Intervals — v2: Best choice for each number of intervals

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-score-of-non-overlapping-intervals/)

## Problem

Each interval is `[left, right, weight]`. Choose at most 4 intervals that do not share any point, with the largest total weight. Return their indices as the lexicographically smallest sorted array.

**Example**
```
[[1,3,2],[4,5,2],[1,5,5],[6,9,3],[6,7,1],[8,9,1]] → [2,3]
```

**Constraints**
* up to `5 * 10^4` intervals

## Approach: Best choice for each number of intervals

> Sort by the end; each interval is skipped or added to the best choice that ends before it starts.

**Weighted interval scheduling.** `best[c][i]` is the best choice of up to `c` intervals among the first `i`, sorted by right end. Taking interval `i` allows only intervals that end before its left end; binary search finds how many these are. A choice stores its weight and sorted indices, so ties are decided by comparing the index arrays. A better partial choice stays better after adding the same index, so this is safe.

* Time: **O(n log n)** — sorting and one search per interval; four layers of constant size.
* Space: **O(n)** — four choices per interval.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3414/v2/FourIntervals.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3414/v2/FourIntervalsTest.java` | JUnit 6 tests |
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

* [v1-try-all-choices](../v1-try-all-choices/README.md): Try all choices (`O(n⁴)` time, `O(1)` space)
