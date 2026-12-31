# 164. Maximum Gap — v2: Radix sort

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-gap/)

## Problem

Return the largest difference between two neighbours in the sorted order of `nums`, or 0 for fewer than two elements. Linear time and space are required.

**Example**
```
[3,6,9,1] → 3
[10]      → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `0 <= nums[i] <= 10^9`

## Approach: Radix sort

> Sort digit by digit in linear time and compare neighbours.

**Two passes of 16 bits.** Counting sort by the lower half of the bits, then by the upper half; since it is stable, the array is sorted afterwards. Numbers up to 10^9 fit into 30 bits.

* Time: **O(n)** — two passes with 65536 counters.
* Space: **O(n)** — the second array and the counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0164/v2/MaximumGap.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0164/v2/MaximumGapTest.java` | JUnit 6 tests |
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

* [v1-sort-with-the-library](../v1-sort-with-the-library/README.md): Sort with the library (`O(n log n)` time, `O(n)` space)
* [v3-buckets-smaller-than-the-gap](../v3-buckets-smaller-than-the-gap/README.md): Buckets smaller than the gap (`O(n)` time, `O(n)` space)
