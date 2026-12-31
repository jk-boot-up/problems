# 2333. Minimum Sum of Squared Difference — v2: Lower the largest differences in buckets

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-sum-of-squared-difference/)

## Problem

Change elements of `nums1` by ±1 at most `k1` times and elements of `nums2` at most `k2` times. Return the smallest possible sum of `(nums1[i] - nums2[i])²`.

**Example**
```
[1,2,3,4], [2,10,20,19], k1 = 0, k2 = 0 → 579
[1,4,10,12], [5,8,6,9], k1 = 1, k2 = 1  → 43
```

**Constraints**
* `n <= 10^5`, values up to `10^5`, `k1, k2 <= 10^9`

## Approach: Lower the largest differences in buckets

> Both budgets act on the differences; always lower the largest ones, a whole level at a time.

**Only differences count.** One step in either array changes one difference by 1, so there are `k1 + k2` steps. Lowering `d` to `d - 1` saves `2d - 1`: the largest first. Count how many differences have each size. From the top, move as many as the budget allows from size `d` to `d - 1`.

* Time: **O(n + V)** — `V` is the largest difference.
* Space: **O(V)** — the buckets.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2333/v2/MinSumSquaredDifference.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2333/v2/MinSumSquaredDifferenceTest.java` | JUnit 6 tests |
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

* [v1-sort-and-lower-in-levels](../v1-sort-and-lower-in-levels/README.md): Sort and lower in levels (`O(n log n)` time, `O(n)` space)
