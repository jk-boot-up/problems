# 354. Russian Doll Envelopes — v1: Quadratic DP

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/russian-doll-envelopes/)

## Problem

`envelopes[i] = [w, h]`. One envelope fits into another only if both its width and its height are strictly smaller (no rotation). Return the most
envelopes that can be nested.

**Example**
```
[[5,4],[6,4],[6,7],[2,3]] → 3   ([2,3] → [5,4] → [6,7])
[[1,1],[1,1],[1,1]]       → 1
```

**Constraints**
* `1 <= envelopes.length <= 10^5`

## Approach: Quadratic DP

> Sort by width; the longest nest ending at an envelope extends the best one that fits inside it.

**Check all smaller ones.** After sorting by width, `dp[i] = 1 + max(dp[j])` over earlier envelopes `j` that are strictly smaller in both dimensions.

* Time: **O(n²)** — every pair.
* Space: **O(n)** — one value per envelope.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0354/v1/RussianDollEnvelopes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0354/v1/RussianDollEnvelopesTest.java` | JUnit 6 tests |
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

* [v2-sort-then-longest-increasing-subsequence](../v2-sort-then-longest-increasing-subsequence/README.md): Sort, then longest increasing subsequence (`O(n log n)` time, `O(n)` space)
