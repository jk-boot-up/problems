# 719. Find K-th Smallest Pair Distance — v2: Search the distance, count pairs

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-k-th-smallest-pair-distance/)

## Problem

The distance of a pair is `|nums[i] - nums[j]|`. Return the `k`-th smallest distance among all pairs `i < j`.

**Example**
```
[1,3,1], k = 1 → 0
[1,1,1], k = 2 → 0
[1,6,1], k = 3 → 5
```

**Constraints**
* `2 <= n <= 10^4`, values up to `10^6`

## Approach: Search the distance, count pairs

> For a limit, a sliding window counts the pairs that are at most this far apart.

**Binary search on the answer.** Sort. For a limit and each right end, move the left end until the distance fits; all elements in between form valid pairs with the right end. The answer is the smallest limit with at least `k` pairs.

* Time: **O(n log n + n log V)** — `V` is the range of values.
* Space: **O(1)** — besides sorting.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0719/v2/KthSmallestPairDistance.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0719/v2/KthSmallestPairDistanceTest.java` | JUnit 6 tests |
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

* [v1-count-every-distance](../v1-count-every-distance/README.md): Count every distance (`O(n² + V)` time, `O(V)` space)
