# 39. Combination Sum — v1: Build up by sums

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/combination-sum/)

## Problem

Given **distinct** positive `candidates` and a `target`, return all unique combinations whose sum is `target`. Each candidate may be
used **any number of times**. Two combinations are different if some number is used a different number of times.

**Example**
```
Input:  candidates = [2,3,6,7], target = 7
Output: [[2,2,3],[7]]
```

**Constraints**
* `1 <= candidates.length <= 30`; `2 <= candidates[i] <= 40`; `1 <= target <= 40`

## Approach: Build up by sums

> Collect all combinations for every sum from 0 to the target.

**Table of combinations.** `ways[s]` holds all combinations with the sum `s`. Take the candidates one after the other; each combination for `s - candidate` plus the candidate is one for `s`. Since candidates are added in order, no combination appears twice. All smaller sums are stored as well, also those that never lead to the target.

* Time: **O(T · C)** — `T` is the target, `C` the number of stored combinations with their lengths; exponential in the worst case.
* Space: **O(T · C)** — all combinations of all sums.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0039/v1/CombinationSum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0039/v1/CombinationSumTest.java` | JUnit 6 tests |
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

* [v2-sorted-backtracking](../v2-sorted-backtracking/README.md): Sorted backtracking (`O(N^(T/M))` time, `O(T/M)` space)
