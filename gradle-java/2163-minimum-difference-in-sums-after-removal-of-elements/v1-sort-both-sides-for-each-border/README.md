# 2163. Minimum Difference in Sums After Removal of Elements — v1: Sort both sides for each border

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-difference-in-sums-after-removal-of-elements/)

## Problem

`nums` has `3n` elements. Remove `n` of them; of the rest (in order), the first `n` form the first part and the others the second. Return the smallest possible `sum(first) - sum(second)`.

**Example**
```
[3,1,2]       → -1
[7,9,5,8,1,3] → 1
```

**Constraints**
* `1 <= n <= 10^5`

## Approach: Sort both sides for each border

> Try every border and sort the numbers on both sides.

**Direct solution.** For a border, sort copies of the two sides and add up the `n` smallest and the `n` largest numbers.

* Time: **O(n² log n)** — sorting for `n + 1` borders.
* Space: **O(n)** — the copies.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2163/v1/MinimumDifferenceAfterRemoval.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2163/v1/MinimumDifferenceAfterRemovalTest.java` | JUnit 6 tests |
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

* [v2-two-heaps-from-both-ends](../v2-two-heaps-from-both-ends/README.md): Two heaps from both ends (`O(n log n)` time, `O(n)` space)
