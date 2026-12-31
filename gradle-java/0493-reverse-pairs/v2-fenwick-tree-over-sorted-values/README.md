# 493. Reverse Pairs — v2: Fenwick tree over sorted values

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Divide & Conquer &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-pairs/)

## Problem

Return the number of pairs `i < j` with `nums[i] > 2 * nums[j]`.

**Example**
```
[1,3,2,3,1] → 2
[2,4,3,5,1] → 3
```

**Constraints**
* `1 <= nums.length <= 5 * 10^4`, values fit in `int`

## Approach: Fenwick tree over sorted values

> Scan from the left and ask how many earlier numbers are larger than twice the current one.

**Rank the values.** Sort a copy to get ranks. For each number, find the first rank whose value exceeds `2 * nums[j]`; the tree tells how many of the earlier numbers have at least this rank. Then add the number itself.

* Time: **O(n log n)** — a binary search and tree operations per number.
* Space: **O(n)** — sorted copy and tree.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0493/v2/ReversePairs.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0493/v2/ReversePairsTest.java` | JUnit 6 tests |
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

* [v1-all-pairs](../v1-all-pairs/README.md): All pairs (`O(n²)` time, `O(1)` space)
* [v3-merge-sort-with-counting](../v3-merge-sort-with-counting/README.md): Merge sort with counting (`O(n log n)` time, `O(n)` space)
