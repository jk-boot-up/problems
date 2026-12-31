# 1043. Partition Array for Maximum Sum — v2: DP over the last part

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/partition-array-for-maximum-sum/)

## Problem

Divide `arr` into consecutive parts of length at most `k`; every element becomes the maximum of its part. Return the largest possible sum.

**Example**
```
[1,15,7,9,2,5,10], k = 3 → 84   (15,15,15,9,10,10,10)
[1], k = 1               → 1
```

**Constraints**
* `1 <= k <= n <= 500`

## Approach: DP over the last part

> The best sum of a prefix ends with a part of length 1 to k.

**Prefix DP.** `best[i]` is the result for the first `i` elements. Try each length of the last part while keeping its maximum: `best[i - length] + max · length`.

* Time: **O(n · k)** — `k` lengths per prefix.
* Space: **O(n)** — one value per prefix.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1043/v2/PartitionForMaximumSum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1043/v2/PartitionForMaximumSumTest.java` | JUnit 6 tests |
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

* [v1-try-every-division](../v1-try-every-division/README.md): Try every division (`O(2^n)` time, `O(n)` space)
