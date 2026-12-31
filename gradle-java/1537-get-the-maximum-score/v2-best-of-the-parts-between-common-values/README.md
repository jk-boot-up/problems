# 1537. Get the Maximum Score — v2: Best of the parts between common values

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/get-the-maximum-score/)

## Problem

`nums1` and `nums2` are strictly increasing. A path runs through one of them from left to right and may switch to the other array at a value that occurs in both. Return the largest sum of the visited values (common values count once), modulo `10^9 + 7`.

**Example**
```
[2,4,5,8,10], [4,6,8,9]      → 30   (2, 4, 6, 8, 10)
[1,3,5,7,9], [3,5,100]       → 109
[1,2,3,4,5], [6,7,8,9,10]    → 40
```

**Constraints**
* up to `10^5` values each

## Approach: Best of the parts between common values

> Paths may only switch at common values, so take the larger partial sum between two of them.

**Merge with two sums.** Always advance the pointer with the smaller value and add it to the sum of its array. When both values are equal, both paths can meet: set both sums to `max(sum1, sum2) + value`. At the end, take the larger sum. Reduce only the final result, because comparisons need the true values.

* Time: **O(m + n)** — each value once.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1537/v2/MaximumPathScore.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1537/v2/MaximumPathScoreTest.java` | JUnit 6 tests |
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

* [v1-recursion-from-each-position](../v1-recursion-from-each-position/README.md): Recursion from each position (`O(m + n)` time, `O(m + n)` space)
