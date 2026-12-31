# 923. 3Sum With Multiplicity — v2: Combine values, not indices

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/3sum-with-multiplicity/)

## Problem

Return the number of index triples `i < j < k` with `arr[i] + arr[j] + arr[k] == target`, modulo `10^9 + 7`.

**Example**
```
[1,1,2,2,3,3,4,4,5,5], target = 8 → 20
[1,1,2,2,2,2], target = 5         → 12
```

**Constraints**
* `3 <= arr.length <= 3000`, `0 <= arr[i] <= 100`

## Approach: Combine values, not indices

> There are only 101 different values; count each and choose triples of values.

**Combinatorics.** For values `x <= y <= z` with the right sum: three different ones give `c(x) · c(y) · c(z)` triples; a value used twice gives `c(c - 1) / 2` choices for it, one used three times `c(c - 1)(c - 2) / 6`.

* Time: **O(n + V²)** — `V = 101` values; `z` follows from `x` and `y`.
* Space: **O(1)** — 101 counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0923/v2/ThreeSumMultiplicity.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0923/v2/ThreeSumMultiplicityTest.java` | JUnit 6 tests |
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

* [v1-count-pair-sums-on-the-way](../v1-count-pair-sums-on-the-way/README.md): Count pair sums on the way (`O(n²)` time, `O(1)` space)
