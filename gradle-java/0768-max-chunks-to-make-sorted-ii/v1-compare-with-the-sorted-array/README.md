# 768. Max Chunks To Make Sorted II — v1: Compare with the sorted array

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-chunks-to-make-sorted-ii/)

## Problem

Split `arr` into as many chunks as possible so that sorting each chunk separately gives the sorted array. Return the number of chunks.

**Example**
```
[5,4,3,2,1] → 1
[2,1,3,4,4] → 4
```

**Constraints**
* `1 <= arr.length <= 2000`

## Approach: Compare with the sorted array

> A chunk can end where the prefix has the same sum as the sorted prefix.

**Prefix sums.** The sorted prefix has the smallest possible sum for its length. Equal sums therefore mean equal numbers in both prefixes.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted copy.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0768/v1/MaxChunksSorted.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0768/v1/MaxChunksSortedTest.java` | JUnit 6 tests |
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

* [v2-maximum-on-the-left-minimum-on-the-right](../v2-maximum-on-the-left-minimum-on-the-right/README.md): Maximum on the left, minimum on the right (`O(n)` time, `O(n)` space)
* [v3-stack-of-chunk-maxima](../v3-stack-of-chunk-maxima/README.md): Stack of chunk maxima (`O(n)` time, `O(n)` space)
