# 532. K-diff Pairs in an Array — v1: Sort and two pointers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/k-diff-pairs-in-an-array/)

## Problem

Return how many different pairs of values `(a, b)` with `|a - b| = k` can be formed from two different positions.

**Example**
```
[3,1,4,1,5], k = 2 → 2   ((1,3), (3,5))
[1,2,3,4,5], k = 1 → 4
[1,3,1,5,4], k = 0 → 1   ((1,1))
```

**Constraints**
* `1 <= nums.length <= 10^4`, `0 <= k <= 10^7`

## Approach: Sort and two pointers

> In the sorted array, move whichever pointer brings the difference closer to k.

**Two pointers in the same direction.** If the difference is too small, move the right pointer; if it is too large, the left one. After a hit, skip all copies of the left value so that the pair is not counted again.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0532/v1/KDiffPairs.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0532/v1/KDiffPairsTest.java` | JUnit 6 tests |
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

* [v2-look-up-the-partner](../v2-look-up-the-partner/README.md): Look up the partner (`O(n)` time, `O(n)` space)
