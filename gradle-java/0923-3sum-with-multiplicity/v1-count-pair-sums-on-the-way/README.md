# 923. 3Sum With Multiplicity — v1: Count pair sums on the way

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

## Approach: Count pair sums on the way

> For each last element, look up how many earlier pairs have the missing sum.

**Running table.** `pairs[s]` is the number of pairs among the earlier elements with sum `s`. First use the current element as the third one, then add all pairs that it forms with earlier elements.

* Time: **O(n²)** — every pair is added once.
* Space: **O(1)** — 201 sums.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0923/v1/ThreeSumMultiplicity.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0923/v1/ThreeSumMultiplicityTest.java` | JUnit 6 tests |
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

* [v2-combine-values-not-indices](../v2-combine-values-not-indices/README.md): Combine values, not indices (`O(n + V²)` time, `O(1)` space)
