# 3202. Find the Maximum Length of Valid Subsequence II — v2: Fix the common remainder

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-maximum-length-of-valid-subsequence-ii/)

## Problem

A subsequence is valid if the sums of all pairs of neighbours have the same remainder when divided by `k`. Return the length of the longest one.

**Example**
```
[1,2,3,4,5], k = 2   → 5
[1,4,2,3,1,4], k = 3 → 4   ([1,4,1,4])
```

**Constraints**
* `2 <= nums.length <= 1000`, `1 <= k <= 1000`

## Approach: Fix the common remainder

> Decide first which remainder all neighbouring sums shall have; then one pass is enough.

**One pass per remainder.** For the remainder `r`, a number with remainder `x` can only follow one with `(r - x) mod k`. `best[x]` is the longest valid subsequence that ends with remainder `x`; with a new number it becomes `best[(r - x) mod k] + 1`.

* Time: **O(n · k)** — one pass for each of the `k` remainders.
* Space: **O(k)** — one array.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3202/v2/ValidSubsequenceTwo.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3202/v2/ValidSubsequenceTwoTest.java` | JUnit 6 tests |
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

* [v1-table-of-the-last-two-remainders](../v1-table-of-the-last-two-remainders/README.md): Table of the last two remainders (`O(n · k)` time, `O(k²)` space)
